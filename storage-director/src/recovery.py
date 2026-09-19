"""Recovery states preserve ambiguity instead of guessing."""
from dataclasses import dataclass

@dataclass(frozen=True)
class RecoveryCase:
    item_id: str
    reason: str
    state: str = "needs_operator"

def open_case(item_id: str, reason: str) -> RecoveryCase:
    if not reason.strip():
        raise ValueError("recovery reason is required")
    return RecoveryCase(item_id, reason)
