"""
Declared AI use: drafted with help from an AI assistant (Claude). Reviewed by Wayne Tong.
"""

import asyncio
import os
import sys

from dotenv import load_dotenv
from pyzeebe import ZeebeClient

from camunda_connection import make_channel

load_dotenv()

START_MODE = os.getenv("START_MODE", "auto").lower()
PROCESS_ID = os.getenv("FULFILMENT_PROCESS_ID", "vendorFulfilment-30")
MESSAGE_NAME = os.getenv("ORDER_START_MESSAGE", "sendVendorOrders")
VENDOR_ID = 10


def sample_order(order_id: str, method: str = "DELIVERY") -> dict:
    """One vendor's part of an order (vendor 10, Green Valley Farm).

    method is DELIVERY or COLLECTION, in capitals like the marketplace sends it,
    so the orderType form can show the customer's choice. The delivery address
    has the same fields as the marketplace's.
    """
    method = method.upper()
    address = {
        "addressLine1": "1 Frenchay Road",
        "addressLine2": "",
        "city": "Bristol",
        "postcode": "BS16 1QY",
    }
    return {
        "customerOrder": {
            "orderId": order_id,
            "customerName": "Sam Taylor",
            "customerEmail": "sam.taylor@example.test",
            "requestedFulfilmentDate": "2026-12-14",
            "fulfilmentMethod": method,
            "deliveryAddress": address if method == "DELIVERY" else None,
            "orderItems": [
                {"vendorId": VENDOR_ID, "productId": "P001", "productName": "Organic Carrots",
                 "requestedQuantity": 3, "unitPrice": 2.50},
                {"vendorId": VENDOR_ID, "productId": "P002", "productName": "Free-range Eggs",
                 "requestedQuantity": 1, "unitPrice": 3.20},
            ],
        },
        "vendorId": VENDOR_ID,
        "vendorOrderId": f"{order_id}-{VENDOR_ID}",
        # "Delivery or collection?" tests this top-level variable.
        "fulfilmentMethod": method,
        "subtotal": 10.70,
        "commission": 0.54,
        "payout": 10.16,
    }


async def main() -> None:
    order_id = sys.argv[1] if len(sys.argv) > 1 else "ORD-1001"
    method = sys.argv[2] if len(sys.argv) > 2 else "DELIVERY"
    variables = sample_order(order_id, method)
    client = ZeebeClient(make_channel())
    print(f"Cluster: {os.getenv('CAMUNDA_CLUSTER_ID') or os.getenv('ZEEBE_ADDRESS', 'localhost:26500')}")
    print(f"Process ID: {PROCESS_ID} (from FULFILMENT_PROCESS_ID in .env), start mode: {START_MODE}")

    started = False
    if START_MODE in ("process", "auto"):
        try:
            result = await client.run_process(bpmn_process_id=PROCESS_ID, variables=variables)
            print(f"Started {PROCESS_ID} for order {order_id} "
                  f"(instance {result.process_instance_key}).")
            started = True
        except Exception as error:  # e.g. the start event is now a message start event
            if START_MODE == "process":
                raise
            print(f"Could not start {PROCESS_ID} directly ({type(error).__name__}), "
                  f"sending the '{MESSAGE_NAME}' message instead.")
            if type(error).__name__ == "ProcessDefinitionNotFoundError":
                print(f"  -> No process with ID {PROCESS_ID} is deployed on this cluster. "
                      "Set FULFILMENT_PROCESS_ID in .env to the Process ID in your Modeler.")
            elif type(error).__name__ == "ProcessDefinitionHasNoStartEventError":
                print(f"  -> {PROCESS_ID} IS deployed, but its start event is a message start "
                      "event only, so the message must match its name exactly. "
                      "If you changed the Process ID, set FULFILMENT_PROCESS_ID in .env.")

    if not started:
        await client.publish_message(
            name=MESSAGE_NAME,
            correlation_key=variables["vendorOrderId"],
            variables=variables,
        )
        print(f"Sent '{MESSAGE_NAME}' for {variables['vendorOrderId']}.")

    print("Check Operate for the new instance. Then answer as the vendor:")
    print(f"    python3 vendor_response.py {variables['vendorOrderId']} yes")


if __name__ == "__main__":
    asyncio.run(main())
