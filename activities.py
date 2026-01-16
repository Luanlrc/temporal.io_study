from temporalio import activity
import time

@activity.defn
def say_hello(name: str) -> str:
    time.sleep(10)
    return f"Hello, {name}!"

@activity.defn
def make_upper(text: str) -> str:
    return text.upper()

@activity.defn
def add_suffix(text: str) -> str:
    return f"{text} 👻"
