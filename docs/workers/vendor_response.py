"""
Declared AI use: drafted with help from an AI assistant (Claude). Reviewed by Wayne Tong
"""

import asyncio
import os
import sys

from dotenv import load_dotenv
from pyzeebe import ZeebeClient

from camunda_connection import make_channel

load_dotenv()

MESSAGE_NAME = "vendorResponse" 


async def main() -> None:
    if len(sys.argv) != 3 or sys.argv[2].lower() not in ("yes", "no"):
        print("Usage: python3 vendor_response.py <orderId> yes|no")
        sys.exit(1)
    order_id, answer = sys.argv[1], sys.argv[2].lower() == "yes"
    client = ZeebeClient(make_channel())
    await client.publish_message(
        name=MESSAGE_NAME,
        correlation_key=order_id,
        variables={"accepted": answer},
    )
    print(f"Sent '{MESSAGE_NAME}' for order {order_id}: accepted = {str(answer).lower()}")


if __name__ == "__main__":
    asyncio.run(main())
