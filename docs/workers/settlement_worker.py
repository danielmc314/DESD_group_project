"""
Weekly settlement job worker (BRFN marketplace, vendor fulfilment, DESD group project)
====================================================================================
 
WHAT THIS FILE DOES
-------------------
In Camunda 8 a *service task* does not run any code by itself. When the
process reaches a service task, the engine creates a "job" with a *job type*
(the text you typed under "Task definition > Job type" in the Modeler) and
waits.
 
This program is a *job worker*: it keeps asking the engine "any jobs of type
X for me?". When it gets one, it runs the matching Python function below,
then tells the engine "done, here are some new process variables", and the
process moves on.
 
There is ONE FUNCTION PER SERVICE TASK in your settlement diagram:
 
    Service task in the diagram               Job type (must match exactly)
    ----------------------------------------  ----------------------------
    Collect sub orders for each vendor        collect-sub-orders
    Check dispute status for each order       check-dispute-status
    Issue payment to vendor for next week     delayed-payment
    Issue refund for customer                 issue-refund-customer
    Generate invoice statement                generate-invoice-statement
    Send invoice statement to vendor          send-invoice-statement
    Issue payment                             issue-payment
    Notify vendor to update bank details      notify-vendor-update-bank
 
("Calculate DMN commission" is a business rule task: the engine runs your
DMN table itself, so it needs no function here.)
 
Everything is MOCKED, as the BRFN case study requires: no real money moves
and no real email is sent. Payments and refunds are sandbox records, and the
"emails" are printed in this window.
 
HOW TO RUN: see SETTLEMENT_GUIDE.md in this folder for every step.
 
    pip install -r requirements.txt
    python settlement_worker.py
 
Declared AI use: this worker was drafted with help from an AI assistant
(Claude) and reviewed by the author. Declare it in your submission.
"""
 
import asyncio
import logging
import os
from datetime import datetime, timedelta, timezone
 
from dotenv import load_dotenv
from pyzeebe import (
    Job,
    ZeebeWorker,
    create_camunda_cloud_channel,
    create_insecure_channel,
)
from pyzeebe.errors import BusinessError
 
# ---------------------------------------------------------------------------
# 1. Settings (read from the .env file in this folder)
# ---------------------------------------------------------------------------
load_dotenv()
 
# Which orders "Check dispute status" reports as disputed, so you can demo
# every path through the "Dispute flagged for order?" gateway:
#   none -> no order is disputed        (straight to Calculate DMN commission)
#   some -> only the first order is     (goes to Handle dispute with vendor)
#   all  -> every order is disputed
MOCK_DISPUTE = os.getenv("MOCK_DISPUTE", "none").lower()
 
# true -> "Issue payment" throws the BPMN error PAYMENT_FAILED (caught by your
# "Payment failed" boundary event) until the "Update bank details" form has
# been submitted with its checkbox ticked. Then the retry succeeds.
MOCK_PAYMENT_FAIL = os.getenv("MOCK_PAYMENT_FAIL", "false").lower() == "true"
 
# The error code the "Payment failed" boundary event catches. It must match
# the Code on that event's error exactly, capitals included.
PAYMENT_FAILED = "PAYMENT_FAILED"
 
logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(message)s", datefmt="%H:%M:%S")
log = logging.getLogger("settlement-worker")
 
 
# ---------------------------------------------------------------------------
# 2. Connect to Camunda
# ---------------------------------------------------------------------------
def make_channel():
    """Open a connection ("channel") to the Camunda engine.
 
    * Camunda 8 Run on your own laptop: nothing to set, it uses
      localhost:26500 (the engine's gRPC port).
    * Camunda SaaS: fill in CAMUNDA_CLUSTER_ID, CAMUNDA_CLIENT_ID,
      CAMUNDA_CLIENT_SECRET and CAMUNDA_CLUSTER_REGION in .env.
    """
    if os.getenv("CAMUNDA_CLUSTER_ID"):
        log.info("Connecting to Camunda SaaS cluster %s", os.getenv("CAMUNDA_CLUSTER_ID"))
        return create_camunda_cloud_channel()
    address = os.getenv("ZEEBE_ADDRESS", "localhost:26500")
    log.info("Connecting to local Camunda at %s", address)
    return create_insecure_channel(grpc_address=address)
 
 
# ---------------------------------------------------------------------------
# 3. Small helpers
# ---------------------------------------------------------------------------
def now_iso() -> str:
    """Current time as text, e.g. 2026-11-30T18:05:00+00:00 (for the audit trail)."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")
 
 
def money(x) -> float:
    """Round to pence."""
    return round(float(x) + 1e-9, 2)
 
 
def start(job: Job) -> dict:
    """Log that a job arrived and give back its variables as a normal dict."""
    log.info("JOB %-28s process instance %s", job.type, job.process_instance_key)
    return dict(job.variables)
 
 
def fake_email(to: str, subject: str, body: str = "") -> dict:
    """Pretend to send an email: print it here and return a record of it."""
    log.info("    [MOCK email] to=%s  subject=%r", to, subject)
    for line in body.splitlines():
        log.info("        | %s", line)
    return {"to": to, "subject": subject, "body": body, "sentAt": now_iso()}
 
 
def disputed(v: dict) -> list:
    """Orders the dispute check flagged (from the multi-instance output collection)."""
    return [o for o in (v.get("disputeChecks") or []) if o.get("disputeFlagged")]
 
 
def undisputed(v: dict) -> list:
    """Orders that can be paid this week. Disputed orders are always left out:
    either the customer was refunded, or the vendor is paid next week."""
    checks = v.get("disputeChecks")
    if checks is None:
        checks = v.get("subOrders") or []
    return [o for o in checks if not o.get("disputeFlagged")]
 
 
def commission_rate(v: dict) -> float:
    """The DMN result. Your business rule task stores it in "calculated".
 
    With one output column, Camunda stores just the number (0.05). If the
    table had several output columns it would be a context such as
    {"commissionRate": 0.05}, so both shapes are handled.
    """
    r = v.get("calculated", v.get("commissionRate"))
    if isinstance(r, dict):
        r = r.get("commissionRate")
    if r is None:
        raise ValueError("No commission rate: check the DMN task's Result variable is 'calculated'")
    return float(r)
 
 
def failed_vendors(v: dict) -> list:
    """Invoices whose vendor's (mock) bank details get rejected."""
    if not MOCK_PAYMENT_FAIL or v.get("bankDetailsUpdated") is True:
        return []
    invoices = v.get("invoices") or []
    return invoices[:1]   # the first vendor's bank rejects the payment
 
 
# ---------------------------------------------------------------------------
# 4. One function per service task
# ---------------------------------------------------------------------------
# Rules for every function:
#   * the dict it RETURNS becomes process variables (you can see them in
#     Operate), so later gateways, forms and tasks can use those names
#   * raising BusinessError("CODE") throws a BPMN error with that code, which
#     an error boundary event with the same code catches
#   * any other Python error makes Camunda retry the job, then show an
#     incident in Operate (the message is printed here as well)
def register_handlers(worker: ZeebeWorker) -> None:
 
    # -- Collect sub orders for each vendor -----------------------------------
    # Writes: subOrders, settlementWeekStart, settlementWeekEnd, payableTotal
    @worker.task(task_type="collect-sub-orders")
    async def collect_sub_orders(job: Job) -> dict:
        start(job)
        today = datetime.now(timezone.utc).date()
        week_start = today - timedelta(days=7)   # last Monday
        week_end = today - timedelta(days=1)     # last Sunday
 
        def fulfilled(day: int) -> str:
            return f"{week_start + timedelta(days=day)}T10:00:00+00:00"
 
        # MOCK: a real system would read last week's fulfilled orders from the
        # database (the fulfilment process's ledger). These four stand in.
        # One customer order (ORD-1002) has items from two vendors, so it
        # becomes two sub-orders: ORD-1002-3 and ORD-1002-4.
        sub_orders = [
            {"vendorOrderId": "ORD-1001-3", "orderId": "ORD-1001", "vendorId": 3,
             "vendorName": "Hillside Farm", "customerId": "C-7",
             "paymentId": "PAY-SANDBOX-1001", "netSale": 13.20, "fulfilledAt": fulfilled(1)},
            {"vendorOrderId": "ORD-1002-3", "orderId": "ORD-1002", "vendorId": 3,
             "vendorName": "Hillside Farm", "customerId": "C-9",
             "paymentId": "PAY-SANDBOX-1002", "netSale": 20.00, "fulfilledAt": fulfilled(2)},
            {"vendorOrderId": "ORD-1002-4", "orderId": "ORD-1002", "vendorId": 4,
             "vendorName": "Bristol Bakes", "customerId": "C-9",
             "paymentId": "PAY-SANDBOX-1002", "netSale": 30.55, "fulfilledAt": fulfilled(2)},
            {"vendorOrderId": "ORD-1003-4", "orderId": "ORD-1003", "vendorId": 4,
             "vendorName": "Bristol Bakes", "customerId": "C-2",
             "paymentId": "PAY-SANDBOX-1003", "netSale": 9.45, "fulfilledAt": fulfilled(4)},
        ]
        log.info("    [MOCK ledger] %d sub-orders for %s to %s", len(sub_orders), week_start, week_end)
        return {
            "subOrders": sub_orders,
            "settlementWeekStart": str(week_start),
            "settlementWeekEnd": str(week_end),
            "payableTotal": money(sum(o["netSale"] for o in sub_orders)),
        }
 
    # -- Check dispute status for each order (multi-instance) -----------------
    # Runs ONCE PER ORDER. The engine puts the current order in "subOrder"
    # (the multi-instance Input element) and the run number in "loopCounter".
    # Writes: disputeResult (the Output element copies it into disputeChecks)
    @worker.task(task_type="check-dispute-status")
    async def check_dispute_status(job: Job) -> dict:
        v = start(job)
        order = dict(v.get("subOrder") or {})
        run_number = int(v.get("loopCounter") or 1)
        if MOCK_DISPUTE == "all":
            flagged = True
        elif MOCK_DISPUTE == "some":
            flagged = run_number == 1
        else:
            flagged = False
        order["disputeFlagged"] = flagged
        log.info("    [MOCK disputes] %s disputed=%s", order.get("vendorOrderId"), flagged)
        return {"disputeResult": order}
 
    # -- Issue payment to vendor for next week (vendor won the dispute) -------
    # Writes: heldOrders, payableTotal (now without the disputed orders)
    @worker.task(task_type="delayed-payment")
    async def delayed_payment(job: Job) -> dict:
        v = start(job)
        pay_on = str(datetime.now(timezone.utc).date() + timedelta(days=7))
        held = [{"vendorOrderId": o["vendorOrderId"], "vendorId": o["vendorId"],
                 "amount": money(o.get("netSale", 0)), "disputeOutcome": "VENDOR",
                 "payOn": pay_on} for o in disputed(v)]
        for h in held:
            log.info("    [MOCK ledger] %s (£%.2f) will be paid on %s",
                     h["vendorOrderId"], h["amount"], pay_on)
        return {"heldOrders": held,
                "payableTotal": money(sum(o.get("netSale", 0) for o in undisputed(v)))}
 
    # -- Issue refund for customer (customer won the dispute) -----------------
    # Writes: customerRefunds, payableTotal (now without the refunded orders)
    @worker.task(task_type="issue-refund-customer")
    async def issue_refund_customer(job: Job) -> dict:
        v = start(job)
        refunds = []
        for o in disputed(v):
            refund = {"refundId": "REFUND-" + o["vendorOrderId"],
                      "vendorOrderId": o["vendorOrderId"],
                      "customerId": o.get("customerId"),
                      "paymentId": o.get("paymentId"),
                      "amount": money(o.get("netSale", 0)),
                      "disputeOutcome": "CUSTOMER",
                      "status": "SANDBOX_REFUNDED",
                      "refundedAt": now_iso()}
            log.info("    [SANDBOX bank] refunded £%.2f to customer %s for %s",
                     refund["amount"], refund["customerId"], refund["vendorOrderId"])
            refunds.append(refund)
        return {"customerRefunds": refunds,
                "payableTotal": money(sum(o.get("netSale", 0) for o in undisputed(v)))}
 
    # -- Generate invoice statement (one invoice per vendor) ------------------
    # Reads:  disputeChecks, calculated (the DMN result, e.g. 0.05)
    # Writes: invoices, commissionTotal
    @worker.task(task_type="generate-invoice-statement")
    async def generate_invoice_statement(job: Job) -> dict:
        v = start(job)
        rate = commission_rate(v)
 
        by_vendor: dict = {}
        for o in undisputed(v):
            by_vendor.setdefault(o["vendorId"], []).append(o)
 
        invoices = []
        for vendor_id, orders in by_vendor.items():
            gross = money(sum(o.get("netSale", 0) for o in orders))
            commission = money(gross * rate)
            payout = money(gross - commission)
            lines = ["vendorOrderId,fulfilledAt,netSale"]
            lines += [f"{o['vendorOrderId']},{o.get('fulfilledAt', '')},{o.get('netSale', 0):.2f}"
                      for o in orders]
            lines += ["",
                      f"Vendor,{orders[0].get('vendorName')}",
                      f"Week,{v.get('settlementWeekStart')} to {v.get('settlementWeekEnd')}",
                      f"Gross sales,{gross:.2f}",
                      f"Commission {rate * 100:g}%,{commission:.2f}",
                      f"Net payout,{payout:.2f}"]
            invoices.append({
                "invoiceId": f"INV-{datetime.now(timezone.utc).date()}-{vendor_id}",
                "vendorId": vendor_id,
                "vendorName": orders[0].get("vendorName"),
                "orderIds": [o["vendorOrderId"] for o in orders],
                "grossSales": gross,
                "commissionRate": rate,
                "commissionAmount": commission,
                "netPayout": payout,
                "statement": "\n".join(lines),
            })
            log.info("    invoice %s: gross £%.2f  commission £%.2f  payout £%.2f",
                     orders[0].get("vendorName"), gross, commission, payout)
        return {"invoices": invoices,
                "commissionTotal": money(sum(i["commissionAmount"] for i in invoices))}
 
    # -- Send invoice statement to vendor -------------------------------------
    # Writes: invoiceEmails
    @worker.task(task_type="send-invoice-statement")
    async def send_invoice_statement(job: Job) -> dict:
        v = start(job)
        emails = [fake_email(f"vendor-{i['vendorId']}@example.test",
                             f"BRFN weekly statement {i['invoiceId']}", i["statement"])
                  for i in v.get("invoices") or []]
        return {"invoiceEmails": emails}
 
    # -- Issue payment ----------------------------------------------------------
    # Writes: payment {status, payouts, total}
    # Throws: PAYMENT_FAILED (when MOCK_PAYMENT_FAIL=true and the bank details
    #         form has not been submitted yet)
    @worker.task(task_type="issue-payment")
    async def issue_payment(job: Job) -> dict:
        v = start(job)
        invoices = v.get("invoices") or []
 
        # Check every vendor's bank details BEFORE paying anybody, so the retry
        # after "Update bank details" can never pay a vendor twice.
        bad = failed_vendors(v)
        if bad:
            log.info("    [SANDBOX bank] bank details rejected for %s", bad[0].get("vendorName"))
            raise BusinessError(PAYMENT_FAILED, f"Bank details rejected for {bad[0].get('vendorName')}")
 
        payouts = []
        for i in invoices:
            p = {"payoutId": "PAYOUT-" + i["invoiceId"], "vendorId": i["vendorId"],
                 "vendorName": i.get("vendorName"), "amount": money(i["netPayout"]),
                 "status": "SANDBOX_PAID", "paidAt": now_iso()}
            log.info("    [SANDBOX bank] paid £%.2f to %s", p["amount"], p["vendorName"])
            payouts.append(p)
        return {"payment": {"status": "PAID", "payouts": payouts,
                            "total": money(sum(p["amount"] for p in payouts))}}
 
    # -- Notify vendor to update bank details ---------------------------------
    # Runs after "Payment failed" catches PAYMENT_FAILED.
    # Writes: bankUpdateRequest (the Update bank details form can show vendorName)
    @worker.task(task_type="notify-vendor-update-bank")
    async def notify_vendor_update_bank(job: Job) -> dict:
        v = start(job)
        vendor = (failed_vendors(v) or v.get("invoices") or [{}])[0]
        email = fake_email(f"vendor-{vendor.get('vendorId', '?')}@example.test",
                           "Your BRFN payout failed: please update your bank details",
                           f"We could not pay £{money(vendor.get('netPayout', 0)):.2f} "
                           "into your account.")
        return {"bankUpdateRequest": {"vendorId": vendor.get("vendorId"),
                                      "vendorName": vendor.get("vendorName"),
                                      "amount": vendor.get("netPayout"),
                                      "to": email["to"], "sentAt": email["sentAt"]}}
 
 
# ---------------------------------------------------------------------------
# 5. Start the worker
# ---------------------------------------------------------------------------
async def main() -> None:
    # Created here because pyzeebe needs a running asyncio loop first.
    worker = ZeebeWorker(make_channel())
    register_handlers(worker)
    log.info("Settlement worker running (dispute: %s, payment fail: %s). Press Ctrl+C to stop.",
             MOCK_DISPUTE, MOCK_PAYMENT_FAIL)
    await worker.work()  # keeps asking the engine for jobs until you stop it
 
 
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log.info("Worker stopped.")
 