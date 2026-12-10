"""
One place that decides WHERE the scripts connect to
Declared AI use: drafted with help from an AI assistant (Claude).
Reviewed by Wayne Tong
"""

import logging
import os

from dotenv import load_dotenv
from pyzeebe import create_camunda_cloud_channel, create_insecure_channel

# Reads ".env" from this folder into environment variables.
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

log = logging.getLogger("camunda-connection")


def using_saas() -> bool:
    return bool(os.getenv("CAMUNDA_CLUSTER_ID"))


def make_channel():
    """Open a gRPC connection ("channel") to the Zeebe engine."""
    if using_saas():
        cluster = os.getenv("CAMUNDA_CLUSTER_ID")
        region = os.getenv("CAMUNDA_CLUSTER_REGION", "bru-2")
        log.info("Connecting to Camunda SaaS cluster %s (region %s)", cluster, region)
        # pyzeebe logs in with OAuth (client id + secret) and gets a token for
        # the audience zeebe.camunda.io, then connects to
        # <cluster>.<region>.zeebe.camunda.io:443 over TLS. It reads
        # CAMUNDA_CLIENT_ID / CAMUNDA_CLIENT_SECRET / CAMUNDA_CLUSTER_REGION /
        # CAMUNDA_OAUTH_URL from the environment by itself. No scope is sent:
        # SaaS doesn't need one for client-credentials logins.
        return create_camunda_cloud_channel(cluster_id=cluster, region=region)

    address = os.getenv("ZEEBE_ADDRESS", "localhost:26500")
    log.info("Connecting to local Camunda at %s", address)
    return create_insecure_channel(grpc_address=address)
