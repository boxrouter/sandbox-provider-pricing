# Maritime

Maritime costs are `reported`. The provider's own cost for the sandbox, matching list price.

Maritime's usage API reports each running interval of each sandbox with its startedAt, endedAt and the costUsd it works out at its published rates; the sandbox object's costSoFarUsd is the same total. The record is written while the sandbox runs and settled 6.7 to 16.1 s after the end in measured sandboxes. A paused sandbox's disk is billed at account level only and never appears in the per-sandbox record. Without a record the cost is unknown.

## How the cost is worked out

Maritime's own costUsd for the sandbox, the sum of its running-interval records from GET /v1/usage, read after they are final; the sandbox object's costSoFarUsd is the same figure. Check: each record's endedAt minus startedAt times the published per-second rate for the allocated vCPU and memory.

What holds it back: Nothing above the provider's own figure exists. A sandbox's usage record settled within 16.1 s of its end in 13 measured sandboxes and equalled its interval times the published rates to rounding.

What would improve it: Nothing. A sandbox with no usage record is read again until the record is final, then left unknown; list prices are never used to make one.

## Rates

From [`maritime@2026-11-24`](../../src/sandbox_provider_pricing/providers/maritime/prices/2026-11-24.yaml), in effect from 2026-11-24, default class `default`.

| Meter | Rate | Billed on | Billed while |
| --- | --- | --- | --- |
| CPU | $0.0055 per vCPU-hour | size requested | running |
| Memory | $0.00275 per GB-hour | size requested | running |
| Disk | $0.08 per GB-month | size requested | paused |

## Billing rules

| Rule | Answer |
| --- | --- |
| Billed on | $0.0055 per vCPU-hour of the allocated vCPUs plus $0.00275 per GB-hour of the allocated memory, each second the machine is awake; disk is included while awake. The allocated disk bills $0.08 per GB-month while paused. A size is what is billed: the record's interval times the allocated rate, whatever the workload did. [^1][^2] |
| Billing starts | A usage interval starts near the machine's own start: the record's startedAt fell 0.2 to 1.1 s before the create call returned in measured sandboxes, inside the create call's own span. [^3] |
| Billing ends | The interval's endedAt is when the machine stops being awake: a delete, a pause, the time limit or an idle kill. Each ended the record's interval within about a second of the end in measured sandboxes, and the time-limit kill ended it at 60.4 s on a 60 s limit. [^1][^3] |
| Rounding | Per second with no minimum. The record carries startedAt and endedAt with six decimals of a second and costUsd with six decimals of a dollar; the published month is 730 hours. [^1][^2] |
| Idle and paused | An idle machine bills the running rate until its idleTimeoutSeconds acts: onIdle kill ends it, onIdle pause stops the vCPU and memory charge and starts the allocated-disk charge at $0.08 per GB-month. The paused disk charge accrues in the account's storage bucket; the per-sandbox usage record shows no paused interval and no disk line. [^1][^2] |
| Image pull | Not stated; the billing page does not break out image load time. To find out: Compare billed seconds for a sandbox created on a cold template with one on a cached template at known awake times. |
| Billed separately | The paused-disk charge is $0.08 per GB-month of the allocated disk while paused, billed at account level. Residential IPs are a $10-a-month add-on never enabled by BoxRouter. A warm pool bills as its spare machines' time. No egress or snapshot storage charge is published for virtual machines. [^1] |
| Left out | The paused-disk charge (the per-sandbox record carries no paused interval; it is priced in the price version as billed while paused but is excluded from the reported per-sandbox figure), snapshot storage (unpublished), plan fees converted to usage credit at the same rates, AI credits prepaid separately, and taxes. [^1][^2] |
| Per-sandbox data | GET /v1/usage with from, to and a sandbox filter returns one row per running interval, paginated by cursor; the window selects whole overlapping intervals and costUsd is never clipped. GET /v1/sandboxes/{id} still answers after a delete with state ended; its costSoFarUsd equals the records' sum but reads 0.000000 in the delete's own second. [^2][^3] |

## Not known yet

- Can a settled usage record change afterwards?
  - To find out: Re-read measured sandboxes' records daily for a week and compare the figures.
- Is the account-month storage bucket's seconds figure the paused-disk meter, and does its charge equal paused disk-GB-months at $0.08?
  - To find out: Pause one sandbox of known disk for a known hour on an otherwise quiet account and read GET /api/billing/metered-usage before and after.
- Is billed awake time different when a sandbox is created on a cold template versus a cached one?
  - To find out: Compare the usage interval against the create call's span for a template the account has not run before.

## Our measurements

- 2026-11-24: [Settle lag of the per-sandbox usage record](evidence/2026-11-24-settle-lag.md). 13 sandboxes of 5 to 120 s running lifetimes — small, medium, a custom 1 vCPU / 2 GiB, API deletes, a pause, a time-limit kill and an idle kill — each had a usage record that stopped moving 6.7 to 16.1 s after the end. One account, one region, the default image.
- 2026-11-24: [Usage record against duration times rate, and the account surfaces](evidence/2026-11-24-usage-records.md). Every record's costUsd equalled its interval times the published rates to rounding; costSoFarUsd equalled the records' sum; the window selects whole overlapping intervals; the paused-disk charge accrues only in the account's storage bucket. One account, 13 sandboxes.
- 2026-11-24: [Live proof through the SPS adapter and a pause-and-resume](evidence/2026-11-24-cost-vs-usage.md). The adapter's cost() and account_cost equalled the provider's own figures for a 62 s run and a pause-and-resume run; the resume produced a second interval record that landed after the delete. One account, two sandboxes.

## Price versions

- [`maritime@2026-11-24`](../../src/sandbox_provider_pricing/providers/maritime/prices/2026-11-24.yaml): from 2026-11-24, read 2026-11-24, in effect now.

This page is generated from [billing.yaml](../../src/sandbox_provider_pricing/providers/maritime/billing.yaml) and the price versions by `make docs`. Edit those, not this file.

[^1]: [maritime.sh/docs/billing.md](https://maritime.sh/docs/billing.md)
[^2]: [2026-11-24-usage-records.md](evidence/2026-11-24-usage-records.md#results)
[^3]: [2026-11-24-settle-lag.md](evidence/2026-11-24-settle-lag.md#results)
