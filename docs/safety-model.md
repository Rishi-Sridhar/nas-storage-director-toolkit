# Safety model

Safety is fail-closed. A pool with unknown capacity is not writable, and a
path matching a protected namespace is never selected by automation.

Deployments should expose media mounts read-only to inspection processes and
use separate, explicitly writable destinations for controlled operations.
Destructive or corrective work requires explicit operator confirmation.

Rollback-first operations preserve the previous ledger state until a new
state is confirmed. The example code models these rules without contacting
any external service.
