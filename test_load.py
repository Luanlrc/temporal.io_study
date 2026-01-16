import asyncio
import uuid
from temporalio.client import Client
from workflows import GreetingFlow

NAMES = ["Luan", "Tatiane", "Aillyn"]

async def main():
    client = await Client.connect("localhost:7233")

    total = 500  # sobe isso pra 2k, 5k, etc.
    handles = []

    for i in range(total):
        name = NAMES[i % len(NAMES)]
        wf_id = f"hello-{i}-{uuid.uuid4()}"  # único sempre

        h = await client.start_workflow(
            GreetingFlow.run,
            name,
            id=wf_id,
            task_queue="say-hello-queue",
        )
        handles.append(h)

        # opcional: evita “estouro” no client
        if i % 100 == 0:
            print(f"Started {i} workflows...")

    print(f"Started {len(handles)} workflows.")

    # Se quiser esperar todos terminarem (opcional):
    # results = await asyncio.gather(*[h.result() for h in handles])
    # print("Done:", len(results))

if __name__ == "__main__":
    asyncio.run(main())
