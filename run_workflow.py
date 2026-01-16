import asyncio
import uuid
from temporalio.client import Client
from workflows import GreetingFlow

async def main():
    client = await Client.connect("localhost:7233", namespace="SayHello")

    for name in ["Luan", "Tatiane", "Aillyn", "Lara", "João", "Maria", "Pedro", "Ana", "Carlos", "Laura", "Rafael", "Julia", "Bruno", "Camila", "Diego", "Fernanda", "Gabriel", "Isabela", "Mateus", "Natália", "Pedro", "Rafael", "Samuel", "Sophia", "Thiago", "Valentina", "William", "Yara", "Zoe"]:
        await client.start_workflow(
            GreetingFlow.run,
            name,
            id=f"greeting-{uuid.uuid4()}",
            task_queue="say-hello-queue",
        )

    print("finished")

if __name__ == "__main__":
    asyncio.run(main())
