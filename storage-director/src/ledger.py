"""Small in-memory ledger for reservations and placements."""
from dataclasses import dataclass, field

@dataclass
class Ledger:
    reservations: dict[str, dict] = field(default_factory=dict)
    placements: dict[str, dict] = field(default_factory=dict)

    def reserve(self, item_id: str, pool: str, bytes_count: int) -> None:
        if item_id in self.reservations:
            raise ValueError("item already reserved")
        self.reservations[item_id] = {"pool": pool, "bytes": bytes_count, "state": "reserved"}

    def place(self, item_id: str, path: str) -> None:
        if item_id not in self.reservations:
            raise KeyError("reservation required")
        self.placements[item_id] = {"path": path, "state": "placed"}
