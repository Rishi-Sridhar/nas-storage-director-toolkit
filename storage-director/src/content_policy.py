"""Path policy with protected namespaces."""
from pathlib import PurePosixPath

def is_protected(path: str, protected: list[str]) -> bool:
    candidate = PurePosixPath(path)
    return any(candidate == PurePosixPath(root) or PurePosixPath(root) in candidate.parents for root in protected)

def allow_automated_write(path: str, protected: list[str]) -> bool:
    return not is_protected(path, protected)
