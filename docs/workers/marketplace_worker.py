"""
Declared AI use: drafted with help from an AI assistant (Claude) and
reviewed by Wayne Tong. Declare it in your submission.
"""

import asyncio
import logging
import os
import uuid
from datetime import date, datetime, timedelta, timezone

from dotenv import load_dotenv
from pyzeebe import Job, ZeebeWorker

import mock_store
from camunda_connection import make_channel

load_dotenv()

# What "verify payment" reports, so you can demo every path of the
# marketplace's "payment result" gateway.
MOCK_PAYMENT_OUTCOME = os.getenv("MOCK_PAYMENT_OUTCOME", "SUCCESS").strip().upper()

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(message)s", datefmt="%H:%M:%S")
log = logging.getLogger("marketplace-worker")


# ---------------------------------------------------------------------------
# Mock data: three local producers and their products
# ---------------------------------------------------------------------------
def default_inventory() -> list:
    """The starting stock. bestBeforeDate is 3 weeks ahead so orders pass the
    marketplace's "check expiry dates" step."""
    best_before = str(date.today() + timedelta(days=21))
    return [
        {"vendorId": 10, "vendorName": "Green Valley Farm", "products": [
            {"productId": "P001", "productName": "Organic Carrots (1kg)", "price": 2.50,
             "availableStock": 40, "bestBeforeDate": best_before},
            {"productId": "P002", "productName": "Free-range Eggs (6)", "price": 3.20,
             "availableStock": 20, "bestBeforeDate": best_before},
        ]},
        {"vendorId": 3, "vendorName": "Hillside Farm", "products": [
            {"productId": "P003", "productName": "Raw Honey (340g)", "price": 6.00,
             "availableStock": 15, "bestBeforeDate": best_before},
            {"productId": "P004", "productName": "Seasonal Veg Box", "price": 12.00,
             "availableStock": 8, "bestBeforeDate": best_before},
        ]},
        {"vendorId": 4, "vendorName": "Bristol Bakes", "products": [
            {"productId": "P005", "productName": "Sourdough Loaf", "price": 4.25,
             "availableStock": 12, "bestBeforeDate": best_before},
            {"productId": "P006", "productName": "Cinnamon Buns (4)", "price": 5.50,
             "availableStock": 10, "bestBeforeDate": best_before},
        ]},
    ]


def get_inventory() -> list:
    inventory = mock_store.load("inventory", None)
    if not inventory:
        inventory = default_inventory()
        mock_store.save("inventory", inventory)
    return inventory


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def start(job: Job) -> dict:
    log.info("JOB %-26s process instance %s", job.type, job.process_instance_key)
    return dict(job.variables)


def order_id_of(v: dict) -> str:
    return (v.get("customerOrder") or {}).get("orderId") or v.get("orderId") or "?"


# ---------------------------------------------------------------------------
# One function per service task
# ---------------------------------------------------------------------------
def register_handlers(worker: ZeebeWorker) -> None:

    # -- retrieve inventory from MySQL (used twice in the marketplace pool) ---
    # Writes: inventory  [{vendorId, vendorName, products: [{productId,
    #         productName, price, availableStock, bestBeforeDate}]}]
    @worker.task(task_type="load-inventory")
    async def load_inventory(job: Job) -> dict:
        start(job)
        inventory = get_inventory()
        count = sum(len(v["products"]) for v in inventory)
        log.info("    [MOCK MySQL] loaded %d products from %d vendors", count, len(inventory))
        return {"inventory": inventory}

    # -- create stripe checkout session ----------------------------------------
    # Reads:  orderId, orderTotal
    # Writes: checkoutSessionId, checkoutUrl, paymentAttempts
    @worker.task(task_type="create-stripe-checkout")
    async def create_stripe_checkout(job: Job) -> dict:
        v = start(job)
        session_id = "cs_test_MOCK_" + uuid.uuid4().hex[:16]
        total = float(v.get("orderTotal") or 0)
        attempts = v.get("paymentAttempts")
        attempts = (attempts if isinstance(attempts, int) and not isinstance(attempts, bool) else 0) + 1
        # MOCK: a placeholder page instead of a real Stripe test checkout.
        url = f"https://example.com/mock-stripe-checkout?session={session_id}&amount={total:.2f}"
        log.info("    [MOCK Stripe] checkout session %s for £%.2f (order %s)",
                 session_id, total, v.get("orderId"))
        return {"checkoutSessionId": session_id, "checkoutUrl": url, "paymentAttempts": attempts}

    # -- verify payment --------------------------------------------------------
    # Writes: paymentSuccessful, paymentStatus, paymentReference, paymentOutcome
    #         (the marketplace's "payment result" gateway tests paymentOutcome)
    @worker.task(task_type="verify-stripe-payment")
    async def verify_stripe_payment(job: Job) -> dict:
        v = start(job)
        outcome = MOCK_PAYMENT_OUTCOME if MOCK_PAYMENT_OUTCOME in (
            "SUCCESS", "DECLINED", "SERVICE_FAILURE") else "SUCCESS"
        status = {"SUCCESS": "paid", "DECLINED": "unpaid", "SERVICE_FAILURE": "error"}[outcome]
        reference = "pi_test_MOCK_" + uuid.uuid4().hex[:16] if outcome == "SUCCESS" else None
        log.info("    [MOCK Stripe] session %s -> %s", v.get("checkoutSessionId"), outcome)
        return {"paymentSuccessful": outcome == "SUCCESS", "paymentStatus": status,
                "paymentReference": reference, "paymentOutcome": outcome}

    # -- create order record ---------------------------------------------------
    # Writes: orderRecord (also saved in mock_data/orders.json)
    @worker.task(task_type="record-order")
    async def record_order(job: Job) -> dict:
        v = start(job)
        order = v.get("customerOrder") or {}
        record = {
            "orderId": order_id_of(v),
            "orderDate": order.get("orderDate"),
            "requestedFulfilmentDate": order.get("requestedFulfilmentDate"),
            "customerName": v.get("customerName"),
            "customerEmail": v.get("customerEmail"),
            "fulfilmentMethod": v.get("fulfilmentMethod"),
            "orderItems": order.get("orderItems") or [],
            "orderTotal": v.get("orderTotal"),
            "paymentReference": v.get("paymentReference"),
            "status": "PAID",
            "recordedAt": now_iso(),
        }
        orders = mock_store.load("orders", [])
        orders = [o for o in orders if o.get("orderId") != record["orderId"]] + [record]
        mock_store.save("orders", orders)
        log.info("    [MOCK MySQL] saved order %s (£%s)", record["orderId"], record["orderTotal"])
        return {"orderRecord": record}

    # -- update product inventory ----------------------------------------------
    # Reads:  customerOrder.orderItems [{productId, requestedQuantity}]
    # Writes: inventoryUpdates, inventory (with the new stock)
    @worker.task(task_type="update-inventory")
    async def update_inventory(job: Job) -> dict:
        v = start(job)
        inventory = get_inventory()
        wanted = {}
        for item in (v.get("customerOrder") or {}).get("orderItems") or []:
            wanted[item.get("productId")] = wanted.get(item.get("productId"), 0) + int(
                item.get("requestedQuantity") or 0)
        updates = []
        for vendor in inventory:
            for product in vendor["products"]:
                qty = wanted.get(product["productId"], 0)
                if qty:
                    old = product["availableStock"]
                    product["availableStock"] = max(0, old - qty)
                    updates.append({"productId": product["productId"], "vendorId": vendor["vendorId"],
                                    "oldStock": old, "newStock": product["availableStock"]})
                    log.info("    [MOCK MySQL] %s stock %d -> %d", product["productId"], old,
                             product["availableStock"])
        mock_store.save("inventory", inventory)
        return {"inventoryUpdates": updates, "inventory": inventory}

    # -- record vendor payments ------------------------------------------------
    # Reads:  vendorPayments [{vendorId, vendorName, subtotal, commission, payout}]
    # Writes: vendorPaymentRecords (each vendor's share, paid at the weekly
    #         settlement in the Vendor payout pool)
    @worker.task(task_type="record-vendor-payments")
    async def record_vendor_payments(job: Job) -> dict:
        v = start(job)
        records = []
        for p in v.get("vendorPayments") or []:
            records.append({
                "vendorOrderId": f"{order_id_of(v)}-{p.get('vendorId')}",
                "vendorId": p.get("vendorId"), "vendorName": p.get("vendorName"),
                "subtotal": p.get("subtotal"), "commission": p.get("commission"),
                "payout": p.get("payout"), "paymentReference": v.get("paymentReference"),
                "status": "AWAITING_FULFILMENT", "recordedAt": now_iso(),
            })
            log.info("    [MOCK MySQL] vendor %s: sale £%s, commission £%s, payout £%s",
                     p.get("vendorName"), p.get("subtotal"), p.get("commission"), p.get("payout"))
        return {"vendorPaymentRecords": records}


async def main() -> None:
    worker = ZeebeWorker(make_channel())
    register_handlers(worker)
    log.info("Marketplace worker running (payment outcome: %s). Press Ctrl+C to stop.",
             MOCK_PAYMENT_OUTCOME)
    await worker.work()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log.info("Worker stopped.")
