# Data change

Document store and version, owner, existing invariants, affected row estimate, downtime budget, recovery point and recovery time. Identify the tested backup.

| Phase | Operation | Idempotency and checkpoints | Validation | Abort or recovery |
|---|---|---|---|---|
| Expand | Add compatible structures | | | |
| Backfill | Bound each batch and preserve unknown values | | | |
| Switch | Compare results and roll readers gradually | | | |
| Contract | Wait through the rollback window | | | |

Record query plans, lock duration, concurrency tests, restore evidence and sign-off before removing old fields.
