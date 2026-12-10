"""
Declared AI use: drafted with help from an AI assistant (Claude). Reviewed by Wayne Tong
"""

import asyncio
import os

from dotenv import load_dotenv
from pyzeebe import ZeebeClient

from camunda_connection import make_channel

load_dotenv()

PROCESS_ID = os.getenv("CUSTOMER_PROCESS_ID", "Process_18mlly9")


async def main() -> None:
    client = ZeebeClient(make_channel())
    print(f"Process ID: {PROCESS_ID} (from CUSTOMER_PROCESS_ID in .env)")
    result = await client.run_process(bpmn_process_id=PROCESS_ID, variables={})
    print(f"Started the customer process (instance {result.process_instance_key}).")
    print("Next: Tasklist -> 'create order'. Pick a date at least 2 days ahead.")


if __name__ == "__main__":
    asyncio.run(main())
