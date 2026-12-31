"""Engine for demo architecture tests."""

class Engine:
    def __init__(self, name: str) -> None:
        self.name = name

    def start(self) -> str:
        return f"{self.name} started"


def start_engine() -> str:
    engine = Engine("demo")
    return engine.start()


def describe_engine() -> str:
    return "engine ready"
