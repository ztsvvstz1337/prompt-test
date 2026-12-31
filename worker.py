"""Worker for demo architecture tests."""

class Worker:
    def __init__(self, queue: str) -> None:
        self.queue = queue

    def run(self) -> str:
        return f"worked {self.queue}"

    def stop(self) -> str:
        return "stopped"


def run_worker() -> str:
    return Worker("demo").run()


def describe_worker() -> str:
    return "worker ready"
