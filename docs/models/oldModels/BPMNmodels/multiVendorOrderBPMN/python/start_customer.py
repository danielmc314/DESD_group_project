



import asyncio
from camunda_orchestration_sdk import (
    CamundaAsyncClient,
    ProcessCreationById,
)

async def main():
    async with CamundaAsyncClient(
        configuration={"CAMUNDA_LOAD_ENVFILE": "true"}
    ) as client:

        process_data = ProcessCreationById.from_dict({
            "processDefinitionId": "Process_18mlly9",
            "variables": {}
        })

        result = await client.create_process_instance(
            data=process_data
        )

        print("Customer process started successfully!")
        print("Instance key:", result.process_instance_key)

if __name__ == "__main__":
    asyncio.run(main())
