from datetime import timedelta
from temporalio import workflow

with workflow.unsafe.imports_passed_through():
    from activities import say_hello, make_upper, add_suffix

@workflow.defn
class GreetingFlow:
    @workflow.run
    async def run(self, name: str) -> str:
        msg = await workflow.execute_activity(
            say_hello, name,
            schedule_to_start_timeout=timedelta(minutes=10),   # pode esperar na fila
            start_to_close_timeout=timedelta(seconds=60),     # tempo de execução (1 tentativa)
            schedule_to_close_timeout=timedelta(minutes=15),   # tempo total (inclui retries)
        )

        upper = await workflow.execute_activity(
            make_upper, msg,
            schedule_to_start_timeout=timedelta(minutes=10),   # pode esperar na fila
            start_to_close_timeout=timedelta(seconds=60),     # tempo de execução (1 tentativa)
            schedule_to_close_timeout=timedelta(minutes=15),   # tempo total (inclui retries)
        )

        final = await workflow.execute_activity(
            add_suffix, upper,
            schedule_to_start_timeout=timedelta(minutes=10),   # pode esperar na fila
            start_to_close_timeout=timedelta(seconds=60),     # tempo de execução (1 tentativa)
            schedule_to_close_timeout=timedelta(minutes=15),   # tempo total (inclui retries)
        )

        return final
