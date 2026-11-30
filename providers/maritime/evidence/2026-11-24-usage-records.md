# The usage record against duration times rate, and the account surfaces

**Date:** 2026-11-24. **Provider:** Maritime. **Result:** Every measured sandbox's final `costUsd` equalled its record's `endedAt - startedAt` times the published per-second rate to within half a micro-dollar (the record's six decimals); `costSoFarUsd` equalled the sum of the records in every case. `GET /v1/usage`'s `from`/`to` select whole overlapping intervals and `costUsd` is never clipped to the window.

## Question

Is the figure in `GET /v1/usage` the published rate times the interval, what do `from`/`to` do, and is there a charge the per-sandbox records never show?

## Method

- The 13 sandboxes of `2026-11-24-settle-lag.md`, plus direct probes of the usage and billing endpoints after the run.
- Arithmetic: for each closed record, `costUsd` against `(endedAt - startedAt) × (vcpu × $0.0055 + memory GB × $0.00275) / 3600`, the published virtual-machine rates. The records name the size (`small`, `medium`, `custom`); the create response gives the allocated `vcpu`, `memoryMib`, `diskGib`.
- Window probes against one known closed record (started 04:04:45.99, ended 04:06:46.91, costUsd 0.000739): windows wholly inside, overlapping the head, overlapping the tail, wholly before, wholly after, reversed `from > to`, and a six-year window.
- Billing surfaces: `GET /api/billing/metered-usage` (account month), `GET /api/v1/usage` and `GET /api/v1/usage/daily` (account windows in compute-minutes and cost-cents), `GET /api/billing/machine-types`.

## Results

**Arithmetic.** All 13 closed records agree with duration times rate within ±5e-7 USD (the largest difference, on the 10 s life, is the record's own 6-decimal rounding of 0.000070 against an expected 0.000070461). Sizes verified: small $0.022/h, medium $0.044/h, custom 1 vCPU + 2048 MiB $0.011/h — each from its own record, matching the published table. Paused time is absent from the record: the paused case's only record covers its 25.67 s running interval and nothing more.

**costSoFarUsd.** The sandbox object's `costSoFarUsd` equalled the sum of its usage records at every settled reading (10 of 13 `0.000000` at the moment the delete returned, then the full figure within about 16 s; see the settle-lag evidence). A running sandbox's `costSoFarUsd` tracks the accruing figure.

**Window semantics.** `GET /v1/usage` requires both `from` and `to` (omitting either answers 400 `to is required` / `from is required`). It returns every interval record overlapping the window — inside, head-only and tail-only windows all returned the same record — and `costUsd` is the whole interval's cost, never clipped. Windows wholly outside return `[]`; `from > to` returns `[]`, not an error. A six-year window and `limit`/`cursor` pagination work (`nextCursor` is returned when a page is cut). `sandbox=<id>` filters to one sandbox.

**Account surfaces.** `GET /api/billing/metered-usage` reports the current billing month only and ignores `from`/`to`: per-machine seconds (`byMachine`, `kind: ephemeral_sandbox`), and a `byType` that separates `ephemeral_sandbox` seconds from `storage` seconds. `GET /api/v1/usage` and `GET /api/v1/usage/daily` report an account window in compute-minutes and integer cost-cents. The per-sandbox records in `GET /v1/usage`, summed over a window, are the precise account figure; the cents surfaces are coarser.

**Paused disk.** While the paused sandbox sat paused, `byType.storage.seconds` accrued (8.2 s before this lane's pauses, 88.9 s after, across lanes' paused sandboxes; the bucket is per type, not per sandbox). No `/v1/usage` row ever carries the paused interval or a disk charge: the published $0.08 per GB-month of paused disk is billed at account level and is invisible in the per-sandbox records.

## Verdict

The per-sandbox usage record is Maritime's own reported figure and equals duration times the published rates to rounding — `reported_at_list_price`. For `account_cost`, sum the records `GET /v1/usage` returns for the window; the sum counts every overlapping interval in full, which is the endpoint's own semantics. The paused-disk charge exists only in the account-month `storage` bucket: a per-sandbox cost read after a pause is the running intervals' cost and no more, and `billing.yaml` lists the paused-disk charge as the excluded charge it is.

## Limits

One account, one day; the arithmetic check covers allocated-size billing only because every measured sandbox billed exactly its allocated rate (no usage-based component exists for virtual machines). Whether a sandbox paused-and-resumed produces a second interval record was not verified: the resume call failed on the rotated secret, so only the pause side is measured. Other lanes' sandboxes ran in the account during the probes; the `byType.storage` figures are account-wide and cannot be attributed to a single sandbox.

## Vendor statement

Maritime confirmed in writing on 2026-11-24 that the cost figures its usage API reports are US dollars at list price, before plan and credit, metered per second, which agrees with the measurements above; the message itself is not published.
