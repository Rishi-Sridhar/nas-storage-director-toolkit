"""Coordinates policy, allocation, and ledger state."""
from .allocator import choose_pool
from .content_policy import allow_automated_write

def plan_placement(item_id: str, destination: str, required_bytes: int, pools: list, protected: list[str], ledger) -> dict:
    if not allow_automated_write(destination, protected):
        return {"status": "refused", "reason": "protected namespace"}
    pool = choose_pool(pools, required_bytes)
    if pool is None:
        return {"status": "refused", "reason": "no pool has confirmed capacity"}
    ledger.reserve(item_id, pool.name, required_bytes)
    return {"status": "reserved", "pool": pool.name, "destination": destination}
