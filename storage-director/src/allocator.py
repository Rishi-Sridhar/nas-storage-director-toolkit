"""Fail-closed capacity allocation primitives."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Pool:
    name: str
    path: str
    capacity_bytes: int | None
    used_bytes: int
    writable: bool = True

    @property
    def free_bytes(self) -> int | None:
        return None if self.capacity_bytes is None else self.capacity_bytes - self.used_bytes

def choose_pool(pools: list[Pool], required_bytes: int) -> Pool | None:
    candidates = [p for p in pools if p.writable and p.free_bytes is not None and p.free_bytes >= required_bytes]
    return max(candidates, key=lambda p: p.free_bytes) if candidates else None
