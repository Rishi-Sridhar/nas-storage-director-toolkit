"""Serializable read-model summaries."""
def pool_summary(pool) -> dict:
    return {"name": pool.name, "path": pool.path, "capacity_bytes": pool.capacity_bytes,
            "used_bytes": pool.used_bytes, "free_bytes": pool.free_bytes, "writable": pool.writable}

def health_summary(pools: list) -> dict:
    unknown = any(p.capacity_bytes is None for p in pools)
    return {"status": "degraded" if unknown else "ready", "pool_count": len(pools),
            "pools": [pool_summary(p) for p in pools]}
