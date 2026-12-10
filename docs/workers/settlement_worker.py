"""
Declared AI use: this worker was drafted with help from an AI assistant
(Claude) and reviewed by Wayne Tong. 
"""

import asyncio
import logging
import os
from datetime import datetime, timedelta, timezone

from dotenv import load_dotenv
from pyzeebe import (
    Job,
    ZeebeWorker,
)
from pyzeebe.errors import BusinessError

from camunda_connection import make_channel

# ---------------------------------------------------------------------------
#  Settings (read from the .env file in this folder)
# ---------------------------------------------------------------------------
load_dotenv()

MOCK_DISPUTE = os.getenv("MOCK_DISPUTE", "none").lower()

# Reasons shown on the handleDispute form for each disputed order (mock data).
MOCK_DISPUTE_REASONS = [
    "Customer says some items arrived damaged",
    "Customer says the order was incomplete",
    "Customer says the order arrived after the agreed date",
    "Customer says the produce was not fresh",
]

MOCK_PAYMENT_FAIL = os.getenv("MOCK_PAYMENT_FAIL", "false").lower() == "true"

PAYMENT_FAILED = os.getenv("PAYMENT_ERROR_CODE", "ERROR-PAYMENT")

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(message)s", datefmt="%H:%M:%S")
log = logging.getLogger("settlement-worker")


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
ther

def fake_email(to: str, subject: str, body: str = "") -> dict:
    """Pretend to send an email: print it here and return a record of it."""
    log.info("    [MOCK email] to=%s  subject=%r", to, subject)
    for line in body.splitlines():
        log.info("        | %s", line)
    return {"to": to, "subject": subject, "body": body, "sentAt": now_iso()}


def disputed(v: dict) -> list:
    """Orders the dispute check flagged (from the multi-instance output collection)."""
    return [o for o in (v.get("disputeChecks") or []) if o.get("disputeFlagged")]


def orders_to_resolve(v: dict) -> list:
    """The disputed order(s) this job should deal with.

    Inside the "Resolve each disputed order" multi-instance subprocess the
    engine puts ONE order in "disputedOrder", so only that vendor's order is
    held or refunded. Without the subprocess (old diagram) every disputed
    order is handled at once, as before.
    """
    one = v.get("disputedOrder")
    return [one] if one else disputed(v)


def add_records(existing, new: list) -> list:
    """Append new records to a list from an earlier loop round, without
    duplicates (a retried job must not hold or refund an order twice)."""
    records = list(existing or [])
    seen = {r.get("vendorOrderId") for r in records}
    records += [r for r in new if r.get("vendorOrderId") not in seen]
    return records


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
    if not MOCK_PAYMENT_FAIL or v.get("bankDetailsUpdated") is True or v.get("bankUpdateRequest"):
        return []
    invoices = v.get("invoices") or []
    return invoices[:1]   # the first vendor's bank rejects the payment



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
        if flagged:
            # MOCK: the reason the customer gave. The handleDispute form shows it.
            order["disputeReason"] = MOCK_DISPUTE_REASONS[(run_number - 1) % len(MOCK_DISPUTE_REASONS)]
        log.info("    [MOCK disputes] %s disputed=%s", order.get("vendorOrderId"), flagged)
        return {"disputeResult": order}

    # -- Hold this order's payout until next week (vendor won the dispute) ---
    # Inside "Resolve each disputed order" this runs once per disputed order
    # the vendor won, for the order in "disputedOrder" only.
    # Writes: heldOrders (grows by one each round), payableTotal
    @worker.task(task_type="delayed-payment")
    async def delayed_payment(job: Job) -> dict:
        v = start(job)
        pay_on = str(datetime.now(timezone.utc).date() + timedelta(days=7))
        held = []
        for o in orders_to_resolve(v):
            h = {"vendorOrderId": o["vendorOrderId"], "vendorId": o["vendorId"],
                 "vendorName": o.get("vendorName"),
                 "amount": money(o.get("netSale", 0)), "disputeOutcome": "VENDOR",
                 "orderStatus": "PAYOUT_HELD", "payOn": pay_on}
            log.info("    [MOCK ledger] %s (£%.2f) held, will be paid on %s",
                     h["vendorOrderId"], h["amount"], pay_on)
            fake_email(f"vendor-{o['vendorId']}@example.test",
                       f"Dispute on {o['vendorOrderId']} resolved in your favour",
                       f"£{h['amount']:.2f} for this order will be paid on {pay_on}.")
            held.append(h)
        return {"heldOrders": add_records(v.get("heldOrders"), held),
                "payableTotal": money(sum(o.get("netSale", 0) for o in undisputed(v)))}

    # -- Refund customer and cancel this vendor order (customer won) -----------
    # Inside "Resolve each disputed order" this runs once per disputed order
    # the customer won. Only the vendor order in "disputedOrder" is cancelled
    # and refunded; the same customer's items from other vendors still count.
    # Writes: customerRefunds (grows by one each round), payableTotal
    @worker.task(task_type="issue-refund-customer")
    async def issue_refund_customer(job: Job) -> dict:
        v = start(job)
        refunds = []
        for o in orders_to_resolve(v):
            refund = {"refundId": "REFUND-" + o["vendorOrderId"],
                      "vendorOrderId": o["vendorOrderId"],
                      "vendorId": o.get("vendorId"),
                      "vendorName": o.get("vendorName"),
                      "customerId": o.get("customerId"),
                      "paymentId": o.get("paymentId"),
                      "amount": money(o.get("netSale", 0)),
                      "disputeOutcome": "CUSTOMER",
                      "orderStatus": "CANCELLED_AFTER_DISPUTE",
                      "status": "SANDBOX_REFUNDED",
                      "refundedAt": now_iso()}
            log.info("    [SANDBOX bank] refunded £%.2f to customer %s for %s",
                     refund["amount"], refund["customerId"], refund["vendorOrderId"])
            fake_email(f"customer-{o.get('customerId')}@example.test",
                       f"Refund for your items from {o.get('vendorName')}",
                       f"£{refund['amount']:.2f} has been refunded for {o['vendorOrderId']}.")
            fake_email(f"vendor-{o.get('vendorId')}@example.test",
                       f"Order {o['vendorOrderId']} cancelled after dispute",
                       "The customer was refunded. This order is removed from this week's payout.")
            refunds.append(refund)
        return {"customerRefunds": add_records(v.get("customerRefunds"), refunds),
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
    # Throws: ERROR-PAYMENT (when MOCK_PAYMENT_FAIL=true and the bank details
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
    # Runs after "Payment failed" catches ERROR-PAYMENT.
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
async def main() -> None:
    # Created here because pyzeebe needs a running asyncio loop first.
    worker = ZeebeWorker(make_channel())
    register_handlers(worker)
    log.info("Settlement worker running (dispute: %s, payment fail: %s). Press Ctrl+C to stop.",
             MOCK_DISPUTE, MOCK_PAYMENT_FAIL)
    await worker.work()  # keeps asking the engine for jobs until stopped


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log.info("Worker stopped.")
