# Archil

Archil costs are `reported`. The provider's own cost for the sandbox, matching list price.

Archil bills allocated vCPUs and memory while a sandbox runs. One recorded usage report matched the published rates; paused compute stayed unchanged in that run. Disk storage and data transfer out are separate charges.

## How the cost is worked out

Allocated vCPUs times hours running at the vCPU rate, plus allocated GiB of memory times hours running at the memory rate; storage and data transfer out are not in the sandbox figure.

What holds it back: One recorded run's usage cost matches list-rate arithmetic; account-rate behavior and separately billed storage or egress remain unverified.

What would improve it: Repeat the comparison on an account with negotiated rates and check whether the reported amount reflects that account's charge.

## Rates

From [`archil@2026-11-26-033000Z`](../../src/sandbox_provider_pricing/providers/archil/prices/2026-11-26-033000Z.yaml), in effect from 2026-11-26, default class `default`.

| Meter | Rate | Billed on | Billed while |
| --- | --- | --- | --- |
| CPU | $0.055 per vCPU-hour | size requested | running |
| Memory | $0.020 per GiB-hour | size requested | running |

## Billing rules

| Rule | Answer |
| --- | --- |
| Billed on | The vCPUs and memory a running sandbox is allocated, sampled each minute, whatever the sandbox actually uses. [^1] |
| Billing starts | Unknown; the first read, about one second after provider running_at, already showed one billed minute and cannot locate the exact start edge. [^2] |
| Billing ends | The usage total stayed unchanged at 0 and 150 s after pause and through 180 s after deletion; this run does not locate the exact metering end edge. [^3] |
| Rounding | One run is consistent with each running interval rounding up to a whole minute: 142.7 s produced 3 minutes, then 20.6 s after resume added 1 minute. Other durations remain unverified. [^2] |
| Idle and paused | Stopped and paused sandboxes accrue no compute charges. An idle sandbox bills as running until its idle timeout (30 minutes without a process connection by default) pauses it. [^1][^4] |
| Image pull | Not stated; the billing page lists no image or pull charge. [^1] |
| Billed separately | Disk storage (active and archive) and data transfer out of Archil are billed separately from sandbox compute, at the rates on Archil's billing page. [^1] |
| Left out | The plan's monthly minimum, credits and Enterprise custom rates are not in the list-rate figure, and neither are disk storage and data transfer out. [^1] |
| Per-sandbox data | Archil's usage endpoint returns a sandbox's vCPU-hours, GiB-hours and cost at the account's rates, updated about once a minute while it runs, and readable for 90 days after the sandbox is deleted. [^5] |

## Not known yet

- Does the usage endpoint report public list rates or the account's negotiated rate when an account has a discount?
  - To find out: Compare its reported rate fields and cost with the public price page and an account invoice on a discounted account.
- Does usage always settle by the adapter's 120 s declaration across different run lengths and end types?
  - To find out: Repeat reads after pause and deletion for multiple durations and plans, including beyond 150 s.

## Our measurements

- 2026-11-26: [Reported usage cost versus list rates](evidence/2026-11-26-cost-vs-list.md). The reported vCPU-hours, GiB-hours, rates and cost agree to six decimal places at each recorded read; one run does not verify account-rate behavior.
- 2026-11-26: [Whole-minute usage increments](evidence/2026-11-26-whole-minute-rounding.md). The two observed running intervals are consistent with rounding each interval up to a minute; a single run cannot establish all duration or start-edge behavior.
- 2026-11-26: [Pause, deletion and usage stability](evidence/2026-11-26-pause-resume-delete.md). Usage was unchanged 150 s after pause and through 180 s after deletion, while the sandbox GET and a never-existing usage GET returned 404; this is one run.

## Price versions

- [`archil@2026-11-26-033000Z`](../../src/sandbox_provider_pricing/providers/archil/prices/2026-11-26-033000Z.yaml): from 2026-11-26, read 2026-11-26, in effect now.
- [`archil@2026-11-25-022600Z`](../../src/sandbox_provider_pricing/providers/archil/prices/2026-11-25-022600Z.yaml): from 2026-11-24, read 2026-11-25, replaced by `archil@2026-11-26-033000Z`.
- [`archil@2026-11-24`](../../src/sandbox_provider_pricing/providers/archil/prices/2026-11-24.yaml): from 2026-11-24, read 2026-11-24, replaced by `archil@2026-11-25-022600Z`.

This page is generated from [billing.yaml](../../src/sandbox_provider_pricing/providers/archil/billing.yaml) and the price versions by `make docs`. Edit those, not this file.

[^1]: [docs.archil.com/administration/billing](https://docs.archil.com/administration/billing)
[^2]: [2026-11-26-whole-minute-rounding.md](evidence/2026-11-26-whole-minute-rounding.md)
[^3]: [2026-11-26-pause-resume-delete.md](evidence/2026-11-26-pause-resume-delete.md)
[^4]: [docs.archil.com/compute/sandboxes/introduction](https://docs.archil.com/compute/sandboxes/introduction)
[^5]: [docs.archil.com/api-reference/sandboxes/get-sandbox-usage](https://docs.archil.com/api-reference/sandboxes/get-sandbox-usage)
