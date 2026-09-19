# Architecture

The toolkit is a compact reference model, not a production service.

- **Allocator** evaluates pool capacity and returns a decision or a clear
  refusal.
- **Ledger** records reservations and placements as explicit state.
- **Orchestrator** coordinates policy checks, allocation, and ledger updates.
- **Recovery and resolution** represent stuck work and require an operator
  choice before state changes.
- **Observability** publishes a stable read model with health and capacity
  summaries.

The normal flow is: request -> protected-path check -> allocation -> ledger
reservation -> operator-visible read model. Unknown capacity or ambiguous
state stops the flow.
