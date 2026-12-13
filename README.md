# NAS Storage Director Toolkit

[Feature tour and demo setup](docs/showcase.md)

![Storage Director web overview rendered with synthetic data](docs/images/web.jpg)

Storage Director is the underlying concept: a small, read-model-first layer
for making storage placement visible, explainable, and safe.

Storage Director is a **read-model-first storage orchestration layer** for
home media automation stacks built around tools like Radarr, Sonarr, and
qBittorrent. It sits between those services and your storage pools, tracking
capacity, placement, and in-flight transfers so that operators (and the
automation itself) never have to guess whether a pool has room, whether a
transfer is safe to retry, or whether a piece of storage is protected from
automated mutation.

This repository is a **public projection** of the Storage Director concept:
a from-scratch, sanitized rebuild of the architecture, safety model, and a
demo UI, intended to explain the design and let people explore it safely.
It is **not** a mirror of any private production deployment, and it
contains no real hostnames, credentials, media libraries, or operational
history.

## Problem statement

Media automation stacks tend to grow storage topology organically: a pool
gets added, an old one gets retired, a migration gets half-finished, and
six months later nobody — human or automation — has a reliable answer to
"is it safe to write here?" Storage Director's premise is that storage
decisions should be made from an explicit, versioned model of capacity and
placement, not by shelling out `df` and hoping.

## What Storage Director does

- Maintains an authoritative **ledger** of capacity, reservations, and
  placements across one or more storage pools.
- Exposes a **read model** (a versioned, fail-closed API contract) that UIs
  and other tools can consume without recomputing storage math themselves.
- Coordinates with Arr-style services and download clients to reserve space
  *before* a transfer starts, and reconcile the ledger once it completes.
- Applies a **content policy** and **protected namespace** model so that
  certain paths are never touched by automated placement or cleanup logic.
- Provides **recovery and resolution** flows for the failure modes that
  matter most in this domain: stuck transfers, orphaned reservations, and
  partial migrations — designed to fail closed rather than guess.

## High-level architecture

```
        ┌─────────────┐     ┌─────────────┐
        │   Radarr /   │     │ qBittorrent │
        │   Sonarr     │     │             │
        └──────┬───────┘     └──────┬──────┘
               │                    │
               ▼                    ▼
        ┌─────────────────────────────────┐
        │           Orchestrator          │
        │  (coordinates clients, policy)  │
        └───────────────┬─────────────────┘
                         │
          ┌──────────────┼──────────────┐
          ▼              ▼              ▼
     ┌─────────┐   ┌───────────┐  ┌─────────────┐
     │Allocator│   │  Ledger   │  │ Recovery /  │
     │         │   │           │  │ Resolution  │
     └─────────┘   └───────────┘  └─────────────┘
                         │
                         ▼
                 ┌───────────────┐
                 │ Observability │
                 │  / Read Model │
                 └───────┬───────┘
                         │
                         ▼
                  ┌─────────────┐
                  │   Demo UI    │
                  └─────────────┘
```

See [docs/architecture.md](docs/architecture.md) for details on each
component.

## Safety-first design

Storage Director is built around a fail-closed philosophy: when the system
is uncertain, it refuses to act rather than guessing. See
[docs/safety-model.md](docs/safety-model.md) for the protected-namespace
concept, read-only media mount principles, and operator confirmation gates.

## Demo vs. production

Everything in this repository — the engine skeleton in
`storage-director/`, the example configuration, and the UI in `ui/` — is a
**public demonstration**, not a deployable production system. The UI ships
wired to a mock backend (`ui/src/api/mockDirectorApi.ts`) with synthetic
data only. There is no default production endpoint anywhere in this repo.
A real deployment would supply its own configuration, its own storage
topology, and its own credentials, none of which belong in a public
repository.

## Quickstart (illustrative)

```bash
# Engine (illustrative — see storage-director/config.example.yaml)
cd storage-director
cp config.example.yaml config.yaml
# edit config.yaml with your own pools, then:
# docker compose up

# Demo UI (mock data only)
cd ui
npm install
npm run dev
```

## Repository layout

- `docs/` — architecture, safety model, runbook, and deployment example.
- `storage-director/` — public engine skeleton illustrating the core
  concepts (allocator, ledger, orchestrator, recovery, resolution,
  content policy, observability).
- `ui/` — sanitized demo frontend, mock-data-only.
- `examples/` — placeholder configuration and synthetic scenario data.

## License

See [LICENSE](LICENSE).
