import asyncio
from temporalio.client import Client
from workflows import SayHello
from time import sleep

async def execute(i: int):
    client = await Client.connect("localhost:7233")
    result = await client.execute_workflow(
            SayHello.run,
            "Luan Cordeiro",
            id=f"my-workflow-id-{i}",
            task_queue="say-hello-queue"
        )
    print(f"Result: {result}")

async def main():
    for i in range(30):
        await execute(i)

if __name__ == "__main__":
    asyncio.run(main())