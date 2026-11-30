# Luxor list prices (2026-11-24)

Read from the live pages on 2026-11-24 (the price version `luxor@2026-11-24` quotes them):

- https://luxor.ai/docs/pricing, Feature Rates: Sandbox vCPU $0.000014 per second; Sandbox Memory $0.0000045 per
  GiB/second; Sandbox Disk $0.00000003 per GiB/second (5 GiB free); Storage $0.20 per GiB/month, from the first
  byte. "Storage is one pool per workspace: snapshots, volumes, runner caches, and sticky disks all draw from it."
  Per hour that is $0.0504 per vCPU, $0.0162 per GiB of memory and $0.000108 per GiB of disk.
- https://luxor.ai/docs/pricing, plans: Starter $0 with $100 of free credits once a payment method is added (5
  concurrent sessions, 4 cores and 8 GB RAM); Team $200 per month billed yearly ($250 monthly) with $100 of credits
  each month (100 concurrent sessions, 16 cores and 64 GB RAM). Credits are spent at the same per-unit rates.
- https://luxor.ai/docs/sandbox/concepts: "A paused session does not count against your concurrent session limit.
  Its preserved state counts against your workspace storage quota."

## What Luxor does not expose

No per-session usage, billed duration or cost field was found. The control plane's messages (`Session`,
`GetSession`, `ListSessions`, `GetWorkspaceSandboxUsage`) were decoded from the SDK's serialized protobuf
descriptors on 2026-11-24 and carry the session's size, state and timestamps (`createdAt`, `readyAt`, `timeoutAt`)
but no charge; `GetWorkspaceSandboxUsage` answers workspace totals only. A session's cost is therefore unknown to
BoxRouter: list prices are never used to make one. The ask for Luxor is in the adapter report.

## What the live API showed about time

`timeoutAt` is the session's lifetime timer. At that time Luxor pauses the session, in a sweep that runs about once
a minute (up to about 64 s late); it does not terminate it. A sticky session has no timer. Paused time is not
counted against the timer. These are facts about the session's lifetime, not about what is billed.
