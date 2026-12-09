import asyncio
import stripe
from camunda_orchestration_sdk import (
    CamundaAsyncClient,
    SyncJobContext,
    WorkerConfig
)

from stripe_checkout import create_checkout_session



def handle_stripe_checkout(job: SyncJobContext) -> dict:

    variables = job.variables.to_dict()

    order_id = variables["orderId"]
    order_total = variables["orderTotal"]

    session = create_checkout_session(
        order_id,
        order_total
    )

    return {
        "checkoutSessionId": session.id,
        "checkoutUrl": session.url
    }

def handle_stripe_verification(job: SyncJobContext) -> dict:
    variables = job.variables.to_dict()

    checkout_session_id = variables["checkoutSessionId"]

    try:
        #retrieve paymewnt infro from stripe
        session = stripe.checkout.Session.retrieve(
            checkout_session_id
        )

        payment_successful = session.payment_status == "paid"

        if payment_successful:
            payment_outcome = "SUCCESS"
        else:
            payment_outcome = "UNPAID"

        return {
            "paymentSuccessful": payment_successful,
            "paymentStatus": session.payment_status,
            "paymentOutcome": payment_outcome,
            "paymentReference": (
                session.payment_intent or session.id
            )
        }

    except stripe.StripeError:
        return {
            "paymentSuccessful": False,
            "paymentStatus": "unkown",
            "paymentOutcome": "SERVICE_FAILURE",
            "paymentReference": checkout_session_id
        }

async def main():
    async with CamundaAsyncClient(
        configuration={"CAMUNDA_LOAD_ENVFILE": "true"}
    ) as client:

        client.create_job_worker(
            config=WorkerConfig(
                job_type="create-stripe-checkout",
                job_timeout_milliseconds=60000
            ),
            callback=handle_stripe_checkout,
            execution_strategy="thread"
        )

        client.create_job_worker(
            config=WorkerConfig(
                job_type="verify-stripe-payment",
                job_timeout_milliseconds=60000
            ),
            callback= handle_stripe_verification,
            execution_strategy="thread"
        )

        print("Stripe workers running...")
        print("Waiting for create-stripe-checkout jobs")

        await client.run_workers()




if __name__ == "__main__":
    asyncio.run(main())

