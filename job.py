import uuid
from dataclasses import dataclass, field
from typing import Any, Callable, Coroutine


@dataclass
class Job:
    fn: Callable[..., Coroutine]
    args: tuple = field(default_factory=tuple)
    kwargs: dict = field(default_factory=dict)
    max_retries: int = 3
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])

    async def run(self) -> Any:
        return await self.fn(*self.args, **self.kwargs)
