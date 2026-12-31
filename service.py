"""Service for demo architecture tests."""

class Service:
    def __init__(self) -> None:
        self.running = False

    def enable(self) -> bool:
        self.running = True
        return self.running

    def status(self) -> str:
        return "running" if self.running else "stopped"


def create_service() -> Service:
    return Service()


def describe_service() -> str:
    return "service ready"
