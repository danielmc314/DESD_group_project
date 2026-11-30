import asyncio
import os

from dotenv import load_dotenv
from pyzeebe import ZeebeClient, create_insecure_channel

load_dotenv()

MESSAGE_NAME = "orderConfirmed"  

SAMPLE_ORDER = {
    "customerOrder": {
        "orderId": "ORD-1001",
        "customerId": "C-7",
        "fulfilmentMethod": "Delivery",
        "orderItems": [
            {"vendorId": 3, "productId": "P1", "productName": "Free-range eggs", "requestedQuantity": 2},
            {"vendorId": 3, "productId": "P2", "productName": "Whole milk", "requestedQuantity": 1, "unitPrice": 1.20},
        ],
    },
    "vendorId": 3,
    "vendorOrderId": "ORD-1001-3",
    "paymentId": "PAY-SANDBOX-1001",
}


async def main() -> None:
    address = os.getenv("ZEEBE_ADDRESS", "localhost:26500")
    client = ZeebeClient(create_insecure_channel(grpc_address=address))
    await client.publish_message(
        name=MESSAGE_NAME,
        correlation_key=SAMPLE_ORDER["vendorOrderId"],
        variables=SAMPLE_ORDER,
    )
    print(f"Sent '{MESSAGE_NAME}' for order {SAMPLE_ORDER['vendorOrderId']}. Check Operate.")


if __name__ == "__main__":
    asyncio.run(main())