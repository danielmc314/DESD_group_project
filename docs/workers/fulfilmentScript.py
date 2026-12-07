"""
HOW TO RUN (short version, see README.md for the full steps)
    pip install -r requirements.txt
    python3 fulfilmentScript.py
    pip3 install pyzeebe python-dotenv
"""

"""
This script 
"""

import asyncio
import logging
import os
import random
import uuid
from datetime import datetime, timezone

from dotenv import load_dotenv
from pyzeebe import (
    Job,
    ZeebeWorker,
    create_camunda_cloud_channel,
    create_insecure_channel,
)
from pyzeebe.errors import BusinessError
# 1. Settings
load_dotenv()

MOCK_STOCK = os.getenv("MOCK_STOCK", "all").lower()
MOCK_REFUND_FAIL = os.getenv("MOCK_REFUND_FAIL", "false").lower() == "true"
MOCK_ITEM_PRICE = float(os.getenv("MOCK_ITEM_PRICE", "2.50"))

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(message)s", datefmt="%H:%M:%S")
log = logging.getLogger("fsWorker")


# 2. Connect to Camunda
def make_channel():
    if os.getenv("CAMUNDA_CLUSTER_ID"):
        log.info("Connecting to Camunda SaaS cluster %s", os.getenv("CAMUNDA_CLUSTER_ID"))
        return create_camunda_cloud_channel()

    address = os.getenv("ZEEBE_ADDRESS", "localhost:26500")
    log.info("Connecting to local Camunda at %s", address)
    return create_insecure_channel(grpc_address=address)

# 3. Small helpers shared by the handlers
def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def mock_id(prefix: str) -> str:
    """A fake reference number such as 'EMAIL-3f9a1c2b'."""
    return f"{prefix}-{uuid.uuid4().hex[:8]}"


def get_order(v: dict) -> dict:
    return v.get("customerOrder") or {}


def vendor_items(v: dict) -> list:
    items = get_order(v).get("orderItems") or []
    vendor_id = v.get("vendorId")
    if vendor_id is None:
        return items
    return [i for i in items if str(i.get("vendorId")) == str(vendor_id)]


def item_price(item: dict) -> float:
    unit = item.get("unitPrice", MOCK_ITEM_PRICE)
    qty = item.get("requestedQuantity", 1)
    return round(float(unit) * float(qty), 2)


def fake_send(channel: str, to: str, subject: str) -> dict:
    ref = mock_id(channel.upper())
    log.info("    [MOCK %s] to=%s  subject=%r  ref=%s", channel, to, subject, ref)
    return {"ref": ref, "to": to, "subject": subject, "sentAt": now_iso()}


def start(job: Job) -> dict:
    v = dict(job.variables)
    log.info("JOB %-30s process instance %s", job.type, job.process_instance_key)
    return v


def register_handlers(w: ZeebeWorker) -> None:
    @w.task(task_type="send-details-to-vendor")
    async def send_order_details_to_vendor(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        items = vendor_items(v)
        vendor = v.get("vendorId", "vendor")
        msg = fake_send("email", f"vendor-{vendor}@example.test",
                        f"New order {order.get('orderId', '?')} ({len(items)} item(s))")
        return {"vendorNotifiedAt": msg["sentAt"], "vendorEmailRef": msg["ref"]}

    @w.task(task_type="check-stock")
    async def check_stock(job: Job) -> dict:
        v = start(job)
        items = vendor_items(v)

        available, unavailable = [], []
        for index, item in enumerate(items):
            if MOCK_STOCK == "none":
                in_stock = False
            elif MOCK_STOCK == "some":
                in_stock = index != 0          # first item is missing
            elif MOCK_STOCK == "random":
                in_stock = random.random() < 0.7
            else:                         
                in_stock = True
            (available if in_stock else unavailable).append(item)

        result = {
            "enoughStock": len(unavailable) == 0,
            "allItemsUnavailable": len(items) > 0 and len(available) == 0,
            "availableItems": available,
            "unavailableItems": unavailable,
            "stockCheckedAt": now_iso(),
        }
        log.info("    stock mode=%s  available=%d  unavailable=%d",
                 MOCK_STOCK, len(available), len(unavailable))
        return result

    @w.task(task_type="notify-customer-accepted")
    async def notify_customer(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        msg = fake_send("email", f"customer-{order.get('customerId', '?')}@example.test",
                        f"Update on your order {order.get('orderId', '?')}")
        return {"customerNotifiedAt": msg["sentAt"], "customerNotificationRef": msg["ref"]}

    @w.task(task_type="mark-order-cancelled")
    async def mark_order_cancelled(job: Job) -> dict:
        v = start(job)
        log.info("    [MOCK db] order %s status -> CANCELLED", get_order(v).get("orderId", "?"))
        return {"orderStatus": "CANCELLED", "cancelledAt": now_iso()}

    @w.task(task_type="notify-customer-frefund")
    async def customer_notified(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        msg = fake_send("email", f"customer-{order.get('customerId', '?')}@example.test",
                        f"Your order {order.get('orderId', '?')} has been cancelled")
        return {"customerCancellationNoticeAt": msg["sentAt"],
                "customerCancellationNoticeRef": msg["ref"]}
    """"
    @w.task(task_type="notify-vendor-prefund")
    async def email_update_to_vendor(job: Job) -> dict:
        v = start(job)
        msg = fake_send("email", f"vendor-{v.get('vendorId', '?')}@example.test",
                        f"Order {get_order(v).get('orderId', '?')} has been updated")
        return {"vendorUpdateEmailedAt": msg["sentAt"], "vendorUpdateEmailRef": msg["ref"]}

    @w.task(task_type="notify-vendor-frefund")
    async def notify_vendor(job: Job) -> dict:
        v = start(job)
        msg = fake_send("notification", f"vendor-{v.get('vendorId', '?')}",
                        f"Action needed on order {get_order(v).get('orderId', '?')}")
        return {"vendorNotifiedAt": msg["sentAt"], "vendorNotificationRef": msg["ref"]}
    """
    @w.task(task_type="issue-full-refund")
    async def issue_full_refund(job: Job) -> dict:
        v = start(job)
        if MOCK_REFUND_FAIL:
            raise BusinessError("REFUND_FAILED", "Sandbox payment provider declined the refund")
        amount = round(sum(item_price(i) for i in vendor_items(v)), 2)
        refund_id = mock_id("REFUND")
        log.info("    [SANDBOX pay] full refund £%.2f for payment %s -> %s",
                 amount, v.get("paymentId", "?"), refund_id)
        return {"refundId": refund_id, "refundAmount": amount,
                "refundType": "FULL", "refundStatus": "SANDBOX_SUCCEEDED",
                "refundedAt": now_iso()}

    @w.task(task_type="notify-customer-prefund")
    async def notify_customer_update_basket(job: Job) -> dict:
        v = start(job)
        order = get_order(v)
        missing = [i.get("productName", i.get("productId")) for i in v.get("unavailableItems") or []]
        msg = fake_send("email", f"customer-{order.get('customerId', '?')}@example.test",
                        f"Some items are unavailable and were removed: {missing}")
        return {"customerBasketUpdatedAt": msg["sentAt"], "customerBasketUpdateRef": msg["ref"]}

    @w.task(task_type="notify-vendor-prefund")
    async def notify_vendor_update_basket(job: Job) -> dict:
        v = start(job)
        keep = [i.get("productName", i.get("productId")) for i in v.get("availableItems") or []]
        msg = fake_send("notification", f"vendor-{v.get('vendorId', '?')}",
                        f"Updated order, please prepare only: {keep}")
        return {"vendorBasketUpdatedAt": msg["sentAt"], "vendorBasketUpdateRef": msg["ref"]}

    @w.task(task_type="prefund-customer-updatebasket")
    async def refund_unfulfilled_items(job: Job) -> dict:
        v = start(job)
        if MOCK_REFUND_FAIL:
            raise BusinessError("REFUND_FAILED", "Sandbox payment provider declined the refund")
        missing = v.get("unavailableItems") or []
        amount = round(sum(item_price(i) for i in missing), 2)
        refund_id = mock_id("REFUND")
        log.info("    [SANDBOX pay] partial refund £%.2f (%d item(s)) for payment %s -> %s",
                 amount, len(missing), v.get("paymentId", "?"), refund_id)
        return {"refundId": refund_id, "refundAmount": amount,
                "refundType": "PARTIAL", "refundStatus": "SANDBOX_SUCCEEDED",
                "refundedAt": now_iso()}


# 4. Start the worker
async def main() -> None:
    worker = ZeebeWorker(make_channel())
    register_handlers(worker)
    log.info("FSworker running (stock mode: %s).", MOCK_STOCK)
    await worker.work()  


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log.info("Worker stopped.")
