"""Explicit operator decisions for ambiguous work."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Resolution:
    item_id: str
    action: str
    operator: str
    note: str

def validate_resolution(resolution: Resolution) -> Resolution:
    if resolution.action not in {"retry", "hold", "cancel"} or not resolution.operator.strip():
        raise ValueError("resolution needs a supported action and operator")
    return resolution
