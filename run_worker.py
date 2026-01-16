import asyncio
import concurrent.futures
from temporalio.client import Client
from temporalio.worker import Worker

from activities import say_hello, make_upper, add_suffix
from workflows import GreetingFlow

async def main():
    client = await Client.connect("localhost:7233", namespace="SayHello")

    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as activity_executor:
        worker = Worker(
            client,
            task_queue="say-hello-queue",
            workflows=[GreetingFlow],
            activities=[say_hello, make_upper, add_suffix],
            activity_executor=activity_executor,
            max_concurrent_activities=5,


        )
        await worker.run()

if __name__ == "__main__":
    asyncio.run(main())
