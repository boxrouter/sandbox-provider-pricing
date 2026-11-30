# Luxor

Luxor costs are `reported`. The provider's own cost for the sandbox, matching list price.

Luxor's per-session cost call (GetSessionCost) reports each session's lines (CPU, memory, disk above the free 5 GiB, and paused storage) with quantities, list-price amounts, a total and a status that turns FINAL 10.6 to 63.0 s after the session ends. The figure is the reported cost. Without a record the cost is unknown.

## How the cost is worked out

Luxor's own totalUsd for the session. Check: each line's quantity × its published rate (vCPU-seconds × $0.000014, GiB-seconds of memory × $0.0000045, GiB-seconds of disk above 5 GiB × $0.00000003, paused-storage GiB-seconds × $0.20 per GiB-month).

What holds it back: Nothing above the provider's own figure exists. Each line amount equals its quantity times the published list rate, and the total equals the sum of the lines.

What would improve it: Nothing. The cost comes from Luxor's per-session cost record; list prices are never used to make one.

## Rates

From [`luxor@2026-11-24`](../../src/sandbox_provider_pricing/providers/luxor/prices/2026-11-24.yaml), in effect from 2026-11-24, default class `default`.

| Meter | Rate | Billed on | Billed while |
| --- | --- | --- | --- |
| CPU | $0.000014 per vCPU-second | size requested | running |
| Memory | $0.0000045 per GiB-second | size requested | running |
| Disk | $0.00000003 per GiB-second | size requested | running |

## Billing rules

| Rule | Answer |
| --- | --- |
| Billed on | $0.000014 per vCPU-second, $0.0000045 per GiB-second and $0.00000003 per GiB-second (the first 5 GiB of root disk are free) of the size the session is allocated, while it is running. Workspace storage (snapshots, volumes, sticky disks) is a separate pool at $0.20 per GiB per month. [^1] |
| Billing starts | Unknown; not yet verified. To find out: Read the provider's billing documentation and verify its records. |
| Billing ends | Unknown; not yet verified. To find out: Read the provider's billing documentation and verify its records. |
| Rounding | Billed per second while a session runs, with no minimums (the pricing page: "Everything is billed per second, with no minimums or per-seat fees"). [^2] |
| Idle and paused | A running session bills its vCPU and memory until it is terminated or paused; Luxor never pauses one for inactivity. A paused session bills no CPU or memory, only its preserved state as a paused-storage line (112 GiB-seconds, $0.000009, for 56 s paused). [^2][^3][^4] |
| Image pull | Unknown; not yet verified. To find out: Read the provider's billing documentation and verify its records. |
| Billed separately | Unknown; not yet verified. To find out: Read the provider's billing documentation and verify its records. |
| Left out | Unknown; not yet verified. To find out: Read the provider's billing documentation and verify its records. |
| Per-sandbox data | Unknown; not yet verified. To find out: Read the provider's billing documentation and verify its records. |

## Not known yet

Nothing open.

## Our measurements

None yet.

## Price versions

- [`luxor@2026-11-24`](../../src/sandbox_provider_pricing/providers/luxor/prices/2026-11-24.yaml): from 2026-11-24, read 2026-11-24, in effect now.

This page is generated from [billing.yaml](../../src/sandbox_provider_pricing/providers/luxor/billing.yaml) and the price versions by `make docs`. Edit those, not this file.

[^1]: [luxor.ai/docs/pricing](https://luxor.ai/docs/pricing)
[^2]: [luxor.ai/pricing](https://luxor.ai/pricing)
[^3]: [luxor.ai/docs/sandbox/concepts](https://luxor.ai/docs/sandbox/concepts)
[^4]: [2026-11-25-session-cost-api.md](evidence/2026-11-25-session-cost-api.md#amounts-against-list-prices)
