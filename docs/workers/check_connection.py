"""
Declared AI use: drafted with help from an AI assistant (Claude).
Reviewed by Wayne Tong
"""

import asyncio
import logging

from pyzeebe import ZeebeClient

from camunda_connection import make_channel

logging.basicConfig(level=logging.INFO, format="%(message)s")


async def main() -> None:
    client = ZeebeClient(make_channel())
    topology = await client.topology()
    print(f"Connected. Gateway version {topology.gateway_version}, "
          f"{topology.cluster_size} broker(s), {topology.partitions_count} partition(s).")
    for broker in topology.brokers:
        print(f"  broker {broker.node_id}: {broker.host}:{broker.port} (version {broker.version})")


if __name__ == "__main__":
    asyncio.run(main())
