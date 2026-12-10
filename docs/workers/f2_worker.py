"""
Vendor fulfilment job worker 
Declared AI use: this worker was drafted with help from an AI assistant
(Claude) and reviewed by Wayne Tong.
"""

import asyncio
import logging
import os
import uuid
from datetime import datetime, timezone

from dotenv import load_dotenv
from pyzeebe import (
    Job,
    ZeebeClient,
    ZeebeWorker,
)

from camunda_connection import make_channel

# ---------------------------------------------------------------------------
# 1. Settings
# ---------------------------------------------------------------------------
load_dotenv()

MOCK_VENDOR_REPLY = os.getenv("MOCK_VENDOR_REPLY", "off").lower()
VENDOR_RESPONSE_MESSAGE = "vendorResponse"

# 
VENDOR_CONFIRMATION_MESSAGE = os.getenv("VENDOR_CONFIRMATION_MESSAGE", "vendorConfirmation")

MOCK_ITEM_PRICE = float(os.getenv("MOCK_ITEM_PRICE", "2.50"))

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(message)s", datefmt="%H:%M:%S")
log = logging.getLogger("vendor-fulfilment")


# ---------------------------------------------------------------------------
def now_iso() -> str:
    """Current time as text, e.g. 2026-11-16T17:05:00+00:00 (good for audit trails)."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def mock_id(prefix: str) -> str:
    """A fake reference number such as 'EMAIL-3f9a1c2b'."""
    return f"{prefix}-{uuid.uuid4().hex[:8]}"


def get_order(v: dict) -> dict:
    """Return the customerOrder variable (from checkout), or {} if missing."""
    return v.get("customerOrder") or {}


def vendor_items(v: dict) -> list:
    """Items of the order that belong to THIS vendor.

    One customer order can contain items from several vendors. If the process
    has a 'vendorId' variable we only keep that vendor's items; otherwise we
    return every item in the order.
    """
    items = get_order(v).get("orderItems") or []
    vendor_id = v.get("vendorId")
    if vendor_id is None:
        return items
    return [i for i in items if str(i.get("vendorId")) == str(vendor_id)]


def vendor_accepted(value):
    """The vendor's answer as True, False or None (no answer yet).

    Works with a checkbox (true / false) and with a dropdown whose values are
    text, such as "orderAccepted" / "orderRejected" in the acceptOrReject form.
    """
    if value is None or isinstance(value, bool):
        return value
    text = str(value).strip().lower()
    if text in ("", "none", "null"):
        return None
    if "reject" in text or text in ("false", "no", "n", "0"):
        return False
    return True


def cancel_reason(v: dict) -> str:
    """Why the order is being cancelled, worked out from `accepted`.

    accepted missing -> the 24-hour timer fired before the vendor answered
    accepted = false -> the vendor rejected the order ("orderRejected" too)
    accepted = true  -> the vendor accepted but didn't prepare it in time
    """
    accepted = vendor_accepted(v.get("accepted"))
    if accepted is None:
        return "vendor did not respond within 24 hours"
    if accepted is False:
        return "vendor rejected the order"
    return "vendor did not prepare the order in time"


def item_price(item: dict) -> float:
    """Price of one line = unitPrice x quantity (mock price if unitPrice missing)."""
    unit = item.get("unitPrice", MOCK_ITEM_PRICE)
    qty = item.get("requestedQuantity", 1)
    return round(float(unit) * float(qty), 2)


def customer_email(order: dict) -> str:
    """The customer's email from the order, or a made-up one for the demo."""
    return order.get("customerEmail") or f"customer-{order.get('customerId', '?')}@example.test"


def response_key(v: dict) -> str:
    """Correlation key for messages about THIS vendor's part of the order.

    One customer order can go to several vendors, so each vendor fulfilment
    instance is identified by vendorOrderId (e.g. ORD-1004-3). Falls back to
    the plain orderId if there is no vendorOrderId.
    """
    return str(v.get("vendorOrderId") or get_order(v).get("orderId") or "")


def fake_send(channel: str, to: str, subject: str) -> dict:
    """Pretend to send an email/notification and return a record of it."""
    ref = mock_id(channel.upper())
    log.info("    [MOCK %s] to=%s  subject=%r  ref=%s", channel, to, subject, ref)
    return {"ref": ref, "to": to, "subject": subject, "sentAt": now_iso()}


def start(job: Job) -> dict:
    """Log that a job arrived and return its variables as a normal dict."""
    v = dict(job.variables)
    log.info("JOB %-30s process instance %s", job.type, job.process_instance_key)
    return v


def register_handlers(w: ZeebeWorker, client: ZeebeClient | None = None) -> None:
    """Attach one handler per service task type to the worker.

    The task_type strings below are copied from YOUR diagram (Vendor
    fulfilment pool). If you rename a Job type in the Modeler, rename it here.

    Reading guide for every handler:
      * it receives `job` (the job the engine gave us)
      * `v = start(job)` gives us the process variables as a dict
      * whatever dict it RETURNS is merged into the process variables,
        so later gateways and tasks can use those names
      * if it raises an ordinary Python exception, Camunda retries the job
        and finally shows an incident in Operate
    """


    # =====================================================================

    # -- Send order details to specific vendor ------------------------------
    # Writes: vendorNotifiedAt, vendorEmailRef
    # After this task the process waits at the event-based gateway for the
    # "vendorResponse" message (or the 24-hour timer).
    @w.task(task_type="send-details-to-vendor")
    async def send_details_to_vendor(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        items = vendor_items(v)
        vendor = v.get("vendorId", "vendor")
        msg = fake_send("email", f"vendor-{vendor}@example.test",
                        f"New order {order.get('orderId', '?')} ({len(items)} item(s)): "
                        "please accept or reject within 24 hours")

        # Optional auto-answer (see MOCK_VENDOR_REPLY). Camunda keeps a
        # published message for 60 seconds, so it is still caught when the
        # process reaches "Vendor response received" a moment later.
        key = response_key(v)
        if MOCK_VENDOR_REPLY in ("yes", "no") and client is not None and key:
            await client.publish_message(
                name=VENDOR_RESPONSE_MESSAGE,
                correlation_key=key,
                variables={"accepted": MOCK_VENDOR_REPLY == "yes"},
            )
            log.info("    [MOCK vendor] auto-replied accepted=%s", MOCK_VENDOR_REPLY == "yes")
        return {"vendorNotifiedAt": msg["sentAt"], "vendorEmailRef": msg["ref"]}

    # -- Send order confirmation to marketplace (fallback only) -------------
    # Your diagram now uses the Send Message CONNECTOR for this task, so
    # Camunda sends the message itself and this handler is never called. It
    # is only here in case the task goes back to a plain service task with
    # Job type "vendorConfirmation".
    # Writes: vendorConfirmationSentAt
    @w.task(task_type="vendorConfirmation")
    async def vendor_confirmation(job: Job) -> dict:
        v = start(job)
        key = response_key(v)
        if client is not None and key:
            await client.publish_message(
                name=VENDOR_CONFIRMATION_MESSAGE,
                correlation_key=key,
                variables={"vendorConfirmed": True, "vendorId": v.get("vendorId")},
            )
            log.info("    published message %r for %s", VENDOR_CONFIRMATION_MESSAGE, key)
        else:
            log.info("    no orderId found, message not published")
        return {"vendorConfirmationSentAt": now_iso()}

    # =====================================================================
    # B. Cancel the order. ONE chain of tasks used by three paths:
    #    vendor rejects, vendor doesn't answer in 24h, vendor doesn't prepare
    #    the order in time. The worker works out which one from `accepted`.
    # =====================================================================

    # -- Order marked as cancelled --------------------------------------------
    # Writes: orderStatus (= "CANCELLED"), cancelReason, cancelledAt
    @w.task(task_type="mark-order-as-cancelled")
    async def mark_order_as_cancelled(job: Job) -> dict:
        v = start(job)
        reason = cancel_reason(v)
        log.info("    [MOCK db] order %s status -> CANCELLED (%s)",
                 get_order(v).get("orderId", "?"), reason)
        return {"orderStatus": "CANCELLED", "cancelReason": reason, "cancelledAt": now_iso()}

    # -- Customer notified (order cancelled) ----------------------------------
    # Writes: customerCancellationNoticeAt, customerCancellationNoticeRef
    @w.task(task_type="notify-customer-cancelled")
    async def notify_customer_cancelled(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        msg = fake_send("email", customer_email(order),
                        f"Your order {order.get('orderId', '?')} has been cancelled "
                        f"({v.get('cancelReason', cancel_reason(v))}). You will get a full refund.")
        return {"customerCancellationNoticeAt": msg["sentAt"],
                "customerCancellationNoticeRef": msg["ref"]}

    # -- Update emailed to vendor (order cancelled) ---------------------------
    # Writes: vendorCancellationNoticeAt, vendorCancellationNoticeRef
    @w.task(task_type="notify-vendor-cancelled")
    async def notify_vendor_cancelled(job: Job) -> dict:
        v = start(job)
        msg = fake_send("email", f"vendor-{v.get('vendorId', '?')}@example.test",
                        f"Order {get_order(v).get('orderId', '?')} was cancelled "
                        f"({v.get('cancelReason', cancel_reason(v))})")
        return {"vendorCancellationNoticeAt": msg["sentAt"],
                "vendorCancellationNoticeRef": msg["ref"]}

    # -- Refund customer (order cancelled) ------------------------------------
    # The customer already paid at checkout, so every cancellation refunds
    # this vendor's part of the order. Sandbox only, no real money.
    # Writes: refundId, refundAmount, refundStatus, refundedAt
    @w.task(task_type="refund-customer")
    async def refund_customer(job: Job) -> dict:
        v = start(job)
        amount = round(sum(item_price(i) for i in vendor_items(v)), 2)
        refund_id = mock_id("REFUND")
        log.info("    [SANDBOX pay] refund £%.2f for payment %s -> %s",
                 amount, v.get("paymentId") or v.get("vendorOrderId", "?"), refund_id)
        return {"refundId": refund_id, "refundAmount": amount,
                "refundStatus": "SANDBOX_SUCCEEDED", "refundedAt": now_iso()}


    # =====================================================================
    # C. Vendor updates the order status: tell the customer
    #    (optional service tasks, one after each "Update order status")
    # =====================================================================

    # -- Notify customer order is being prepared ------------------------------
    # Writes: customerPreparingNoticeAt, customerPreparingNoticeRef
    @w.task(task_type="notify-customer-preparing")
    async def notify_customer_preparing(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        msg = fake_send("email", customer_email(order),
                        f"Your order {order.get('orderId', '?')} is being prepared")
        return {"customerPreparingNoticeAt": msg["sentAt"], "customerPreparingNoticeRef": msg["ref"]}

    # -- Notify customer: ready for collection --------------------------------
    # Writes: customerReadyNoticeAt, customerReadyNoticeRef
    @w.task(task_type="notify-customer-ready")
    async def notify_customer_ready(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        msg = fake_send("email", customer_email(order),
                        f"Your order {order.get('orderId', '?')} is ready for collection")
        return {"customerReadyNoticeAt": msg["sentAt"], "customerReadyNoticeRef": msg["ref"]}

    # -- Notify customer: out for delivery ------------------------------------
    # Writes: customerDeliveryNoticeAt, customerDeliveryNoticeRef
    @w.task(task_type="notify-customer-delivery")
    async def notify_customer_delivery(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        msg = fake_send("email", customer_email(order),
                        f"Your order {order.get('orderId', '?')} is out for delivery")
        return {"customerDeliveryNoticeAt": msg["sentAt"], "customerDeliveryNoticeRef": msg["ref"]}


    # -- Record order for weekly settlement -----------------------------------
    # Last step of a fulfilled order. Writes the audit-trail entry that the
    # weekly Vendor payout process reads ("Collect sub orders for each
    # vendor"). 
    @w.task(task_type="record-for-settlement")
    async def record_for_settlement(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        # subtotal comes from the marketplace; work it out if it's missing
        net_sale = round(float(v.get("subtotal") or sum(item_price(i) for i in vendor_items(v))), 2)
        entry = {
            "ledgerEntryId": f"LED-{v.get('vendorOrderId') or order.get('orderId', '?')}",
            "vendorOrderId": v.get("vendorOrderId"),
            "orderId": order.get("orderId"),
            "vendorId": v.get("vendorId"),
            "customerEmail": order.get("customerEmail"),
            "commission": v.get("commission"),
            "payout": v.get("payout"),
            "paymentId": v.get("paymentId"),
            "fulfilmentMethod": v.get("fulfilmentMethod") or order.get("fulfilmentMethod"),
            "netSale": net_sale,
            "fulfilledAt": now_iso(),
        }
        log.info("    [MOCK ledger] recorded %s  £%.2f for weekly settlement",
                 entry["ledgerEntryId"], net_sale)
        return {"ledgerEntry": entry}

    # =====================================================================
    # D. Vendor is late preparing the order (optional)
    #    Non-interrupting timer on "Prepare order" -> this reminder.
    # =====================================================================

    # -- Remind vendor to prepare the order -----------------------------------
    # Writes: vendorReminderSentAt, vendorReminderRef
    @w.task(task_type="notify-vendor-reminder")
    async def notify_vendor_reminder(job: Job) -> dict:
        v = start(job)
        msg = fake_send("email", f"vendor-{v.get('vendorId', '?')}@example.test",
                        f"Reminder: order {get_order(v).get('orderId', '?')} is due soon "
                        "and has not been marked as prepared")
        return {"vendorReminderSentAt": msg["sentAt"], "vendorReminderRef": msg["ref"]}



# ---------------------------------------------------------------------------
async def main() -> None:
    # The worker is created here (not at the top of the file) because pyzeebe
    # needs a running asyncio event loop before it can open the connection.
    channel = make_channel()
    worker = ZeebeWorker(channel)
    client = ZeebeClient(channel)   # used to publish messages (vendor auto-reply)
    register_handlers(worker, client)
    log.info("Vendor fulfilment worker running (MOCK_VENDOR_REPLY=%s). Press Ctrl+C to stop.",
             MOCK_VENDOR_REPLY)
    await worker.work()  # loops forever, picking up jobs as they appear until stopped


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log.info("Worker stopped.")
