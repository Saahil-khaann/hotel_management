from typing import Any


class Container:
    """Application dependency container."""

    def __init__(self, config: Any) -> None:
        self.config = config
