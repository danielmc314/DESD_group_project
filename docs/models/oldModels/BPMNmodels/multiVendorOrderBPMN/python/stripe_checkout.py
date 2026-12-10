import os
import sys
from decimal import Decimal
from pathlib import Path

import stripe
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

stripe.api_key = os.environ["STRIPE_SECRET_KEY"]


def create_checkout_session(order_id, order_total):

    ##convert price to pennys instesad of pounds
    amount_penny = int(
        (Decimal(str(order_total)) * 100).quantize(Decimal("1"))
    )

    if amount_penny <= 0:
        raise ValueError("order total must be positive")

    session = stripe.checkout.Session.create(
        mode="payment",
        allowed_payment_method_types=["card"],
        client_reference_id=order_id,
        line_items=[
            {
                "price_data":{
                    "currency": "gbp",
                    "product_data": {
                        "name": f"BRFN order {order_id}"
                    },
                    "unit_amount": amount_penny,
                },
                "quantity": 1
            }
        ],
        success_url=(
            "https://example.com/success"
            "?session_id={CHECKOUT_SESSION_ID}"
        ),
        cancel_url="https://example.com/cancel",
        metadata={"orderId": order_id}
    )

    return session




if __name__ == "__main__":
    order_id = sys.argv[1]
    order_total = sys.argv[2]

    session = create_checkout_session(order_id, order_total)

    print("Checkout Session ID:", session.id)
    print("Stripe Checkout URL:", session.url)
