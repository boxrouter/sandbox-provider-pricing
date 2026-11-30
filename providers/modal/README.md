# Modal

Modal costs are `reported`. The provider's own cost for the sandbox, matching list price.

Modal states each sandbox's own compute cost (CPU, memory and GPU) in that sandbox's statistics. A sandbox's cost is that figure, read at least 120 seconds after Modal's finished_at. Network egress is not in it: Modal puts egress only on the bill of an App, which an account's sandboxes share. Across 6,224 sandboxes that each had an App of their own (November 2026), egress was 1.6% of the billed total, nothing for the median sandbox and up to 93% of one sandbox's bill. How long the statistics are kept is not verified.

## How the cost is worked out

Modal's own statistics of the sandbox: the sum of its cost per resource, compute only (network egress is left out), read at least 120 seconds after finished_at. An image preparation is priced from the hourly rows of its own stopped App, read at least 600 seconds after it stopped. Otherwise unknown.

What holds it back: Network egress is not in Modal's per-sandbox figure, so a reported sandbox cost covers compute (CPU, memory and GPU) only.

What would improve it: A per-sandbox figure from Modal that includes network egress.

## Rates

From [`modal@2026-11-05-065702Z`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-11-05-065702Z.yaml), in effect from 2026-10-11, default class `default`.

| Meter | Rate | Billed on | Billed while |
| --- | --- | --- | --- |
| CPU | $0.00003942 per core-second | larger of requested and used | running |
| Memory | $0.00000667 per GiB-second | larger of requested and used | running |
| Network egress | $0.04 per GiB |  |  |
| GPU | per GPU model (11 models in the price version) | size requested | running |

Region multipliers when a region is chosen: us x1.15, us-west x1.75.

## Billing rules

| Rule | Answer |
| --- | --- |
| Billed on | CPU (physical cores, 1 core = 2 vCPUs) and memory (GiB), each on the larger of requested and actual use. No sandbox cost is calculated from the request. Minimum request 0.125 cores and 128 MiB. [^1][^2][^3] |
| Billing starts | Measured on 2026-10-11, not complete. Billing starts at about when Modal sets the sandbox's creation time, 20 to 70 ms before the create call returns. It does not start when the call is sent. [^4] |
| Billing ends | At Modal's finished_at. A sandbox's statistics stop growing within 30 seconds of it. On 325 one-sandbox Apps the median bill was 2.22 seconds below created_at to finished_at at list rates, and the exact edge and rounding are unsettled. [^5][^6] |
| Rounding | Billed per second, and Modal's billing page lists no minimum time increment. How a partial second is rounded is not stated. [^1][^7] |
| Idle and paused | Not stated for sandboxes. The pricing page bills a 60-second default keep-alive for applications that take inputs, but does not say whether it applies to sandboxes. Sandboxes have a timeout (5 minutes by default, up to 24 hours) and an optional idle timeout, neither tied to billing. We have not measured this. [^1][^2][^8] |
| Image pull | Modal's pages do not say. In our check, five cold images with pulls of 20 to 133 s were not billed (620 s billed against 611 s from create returned and 1,016 s from create sent). [^1][^9] |
| Billed separately | Region multiplier on CPU, memory and GPU of 1.15 (broad region) or 1.75 (narrow region). Egress $0.04 per GiB above a workspace allowance, billed from 2026-10-01. Volumes $0.09 per GiB-month. GPUs per second by model. No snapshot or image storage price is stated. [^1][^10][^11][^12] |
| Left out | Plan fees (Starter $0, Team $250 per month), monthly free credits, credit programs, discounts, taxes, and the egress allowance. The list-price figure also leaves out volumes, snapshot retention and egress. A reported sandbox cost also leaves out its network egress. [^1][^13] |
| Per-sandbox data | A sandbox's statistics give its cost per resource without network egress, and were readable 4 days after it ended; Modal calls it an estimate at current rates. The billing report gives each App's hourly cost, egress included, never split by sandbox. [^5][^7] |

## Not known yet

- How long are a sandbox's statistics kept, and can Modal revise them after they settle?
  - To find out: Re-read the statistics of ended sandboxes beyond 4 days and record any change or disappearance.
- Are a stopped image-preparation App's lifecycle, layout and sandbox list populated and stable, so its rows can be priced?
  - To find out: Build an image in its own App, stop it, then read AppGetLifecycle, AppGetLayout and the finished sandbox list; until then preparations stay unknown.
- Why is the reported amount below the created_at-to-finished_at list-rate price by 2.22 seconds at the median?
  - To find out: Repeat isolated CPU-only and memory-heavy cases in a region without a multiplier and compare provider times with the hourly bill.
- How long are App billing rows retained, and can Modal revise them after the observed window?
  - To find out: Re-read stopped-App rows beyond 2 hours 5 minutes after hour close and record any later changes or disappearance.
- Does the 60-second keep-alive described for applications apply to sandboxes?
  - To find out: Compare a sandbox's hourly App rows with its provider lifecycle span after it has been idle for over 60 seconds.
- Do a GPU sandbox's CPU and memory bill at the Sandbox rate or the standard rate?
  - To find out: Compare the hourly bill of a per-App GPU sandbox with its CPU and memory priced at each rate.

## Our measurements

- 2026-11-28: [Per-sandbox statistics against the App bill](evidence/2026-11-28-per-sandbox-statistics.md). On 300 one-sandbox Apps the CPU and memory figures equal the bill within $0.00000002; network egress is on the bill only. 41 sandboxes of 0.25 to 60 s had their final figure 15 or 20 s after the end.
- 2026-11-22: [When a finished sandbox's cost is first known](evidence/2026-11-22-cost-first-known.md). 6 of 6 sandboxes had a known cost 607 to 716 s after the destroy call returned (median 652 s). No figure changed while it was watched after that.
- 2026-11-16: [What the cpu argument bills, and what a benchmark box cost](evidence/2026-11-16-cpu-argument-billing.md). A sandbox created with cpu=N is billed N cores at the core rate and shows N CPUs to its guest. 320 benchmark sandboxes of 4 vCPU billed 98% of four cores' price and 157% of two cores'. Whether a size request means a CPU the guest sees or a hardware thread was not settled.
- 2026-10-24: [Per-sandbox cost through one Modal App per sandbox](evidence/2026-10-23-per-app-bill.md). Each of 325 Apps held one sandbox, and the rows of the six sandboxes that crossed an hour summed correctly. Final values appeared within 315 seconds of the sandbox's end and did not change before the last read. Longer retention was not tested.
- 2026-10-11: [Billing boundary against the hourly per-App bill](evidence/2026-10-11-hourly-bill-batch.md). 20 cached and 5 cold sandboxes. Image pulls were not billed and billing starts at about create returned. The end edge is unresolved, and the bill is 1.3% below (cached) and 1.5% above (cold) the shortest edge-based total.

## Price versions

- [`modal@2026-11-05-065702Z`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-11-05-065702Z.yaml): from 2026-10-11, read 2026-11-05, in effect now.
- [`modal@2026-11-05-065701Z`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-11-05-065701Z.yaml): from 2026-10-11, read 2026-11-05, replaced by `modal@2026-11-05-065702Z`.
- [`modal@2026-11-05-065700Z`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-11-05-065700Z.yaml): from 2026-10-11, read 2026-11-05, replaced by `modal@2026-11-05-065701Z`.
- [`modal@2026-11-05-055300Z`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-11-05-055300Z.yaml): from 2026-10-11, read 2026-11-05, replaced by `modal@2026-11-05-065700Z`.
- [`modal@2026-10-30-103442Z`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-10-30-103442Z.yaml): from 2026-10-11, read 2026-10-30, replaced by `modal@2026-11-05-055300Z`.
- [`modal@2026-10-29-163500Z`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-10-29-163500Z.yaml): from 2026-10-11, read 2026-10-29, replaced by `modal@2026-10-30-103442Z`.
- [`modal@2026-10-24-065000Z`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-10-24-065000Z.yaml): from 2026-10-11, read 2026-10-24, replaced by `modal@2026-10-29-163500Z`.
- [`modal@2026-10-20-061900Z`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-10-20-061900Z.yaml): from 2026-10-11, read 2026-10-20, replaced by `modal@2026-10-24-065000Z`.
- [`modal@2026-10-20`](../../src/sandbox_provider_pricing/providers/modal/prices/2026-10-20.yaml): from 2026-10-11, read 2026-10-20, replaced by `modal@2026-10-20-061900Z`.

This page is generated from [billing.yaml](../../src/sandbox_provider_pricing/providers/modal/billing.yaml) and the price versions by `make docs`. Edit those, not this file.

[^1]: [modal.com/pricing](https://modal.com/pricing)
[^2]: [modal.com/docs/guide/sandbox-resources](https://modal.com/docs/guide/sandbox-resources)
[^3]: [modal.com/docs/guide/resources](https://modal.com/docs/guide/resources)
[^4]: [2026-10-11-hourly-bill-batch.md](evidence/2026-10-11-hourly-bill-batch.md#verdict)
[^5]: [2026-11-28-per-sandbox-statistics.md](evidence/2026-11-28-per-sandbox-statistics.md#results)
[^6]: [2026-10-23-per-app-bill.md](evidence/2026-10-23-per-app-bill.md#verdict)
[^7]: [modal.com/docs/guide/billing](https://modal.com/docs/guide/billing)
[^8]: [modal.com/docs/guide/sandboxes](https://modal.com/docs/guide/sandboxes)
[^9]: [2026-10-11-hourly-bill-batch.md](evidence/2026-10-11-hourly-bill-batch.md#results)
[^10]: [modal.com/docs/guide/region-selection](https://modal.com/docs/guide/region-selection)
[^11]: [modal.com/docs/guide/network-egress-billing](https://modal.com/docs/guide/network-egress-billing)
[^12]: [modal.com/docs/guide/sandbox-snapshots](https://modal.com/docs/guide/sandbox-snapshots)
[^13]: [2026-10-20-061900Z.yaml](../../src/sandbox_provider_pricing/providers/modal/prices/2026-10-20-061900Z.yaml)
