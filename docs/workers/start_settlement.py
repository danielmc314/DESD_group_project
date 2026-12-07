"""
Start one weekly settlement run NOW (optional, only for Option B in SETTLEMENT_GUIDE.md).
 
Your settlement process starts on a timer (every Monday 00:00). A timer start
event can't be started by the Modeler's Run button, so for a live demo you can
add a second start event to the same process: a MESSAGE start event with the
message name below. This script publishes that message, which starts one
instance straight away. The Monday timer keeps working as before.
 
    python start_settlement.py
 
Declared AI use: drafted with help from an AI assistant (Claude).
"""
 
import asyncio
import os
 
from dotenv import load_dotenv
from pyzeebe import ZeebeClient, create_camunda_cloud_channel, create_insecure_channel
 
load_dotenv()
 
# Must match the "Name" of the message on your message start event exactly.
MESSAGE_NAME = "StartSettlement"
 
 
async def main() -> None:
    if os.getenv("CAMUNDA_CLUSTER_ID"):
        channel = create_camunda_cloud_channel()
    else:
        channel = create_insecure_channel(grpc_address=os.getenv("ZEEBE_ADDRESS", "localhost:26500"))
    client = ZeebeClient(channel)
    # A message START event needs no correlation key, so it is left empty.
    await client.publish_message(name=MESSAGE_NAME, correlation_key="")
    print(f"Sent '{MESSAGE_NAME}'. A new settlement instance should appear in Operate.")
 
 
if __name__ == "__main__":
    asyncio.run(main())
 