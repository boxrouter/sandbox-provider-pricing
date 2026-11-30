# Maritime: adapter `cost()`/`account_cost` against the provider's own figures (2026-11-24)

## Question

Does the SPS adapter's `cost()` equal the sum of Maritime's own `/v1/usage` records and the
sandbox's `costSoFarUsd`, does `account_cost` equal the account-wide windowed sum, and does a
pause-and-resume produce a second interval record?

## Method

`proof_run.py` / `proof_salvage.py` (lane scratch dir) under `provider-slot run maritime`, run
`bx-mcost-proof`, data `data/bx-mcost-proof-salvage-1124t055926.json`.

- Case A: create (small, 900 s lifetime), sleep 62 s, destroy; poll `cost()` to `final`, then
  read `GET /v1/usage?sandbox=` and `GET /v1/sandboxes/{id}` directly.
- Case B: create, run 15 s, `POST .../pause`, hold ~40 s, wake with a data-plane request, destroy.
- Account: `account_cost(window)` over the whole run, then a direct `GET /v1/usage` over the
  same `[start, end]` with no sandbox filter; `GET /api/billing/metered-usage` before and after.

## Results

**Case A** (`sbx-7gxavwq3haqfmzsf`, interval 05:56:09.126–05:57:11.915, 62.79 s). `cost()`
`final` **0.000384** USD = `/v1/usage` sum = `costSoFarUsd`. All equal.

**Case B** (`sbx-cknviik6pzhbqwje`). The pause at 05:57:38 closed interval 1
(05:57:12.788–05:57:28.453, 15.66 s, 0.000096). The resume wake (a data-plane exec) took ~40 s:
interval 2 ran 05:58:18.868–05:59:29.188 (70.32 s, 0.000430), but the control-plane `state`
still read `paused` 45 s after the wake request, so the adapter's resume wait timed out and the
script destroyed the sandbox separately. **The pause-and-resume produced two interval records**,
the vendor's claim confirmed. Settled: `costSoFarUsd` **0.000526** = 0.000096 + 0.000430.

**Late record.** Interval 2's record was absent from `/v1/usage` one second after the destroy
(`costSoFarUsd` then read 0.000096 — it reflects only the records written so far) and present
minutes later (0.000526). A settled row never changed; the set grew by appending.

**Adapter `cost()` status.** With both intervals visible the adapter reports `final` 0.000526
(lines sum to total). A read between the destroy and interval 2's record landing reported
`final` too early on the record set then visible — the adapter's final rule was fixed to wait
for the row covering the sandbox's own end (or the declared settle window) rather than "every
row present is closed"; regression test `test_cost_stays_accruing_while_records_still_land`.

**`account_cost`.** Window 05:56:00–05:59:30Z (the run's whole span): adapter **0.000512** USD
= the direct `/v1/usage` read of the same window (5 rows: the two case sandboxes plus three
other lanes' sandboxes at 0.000006, 0.000006, 0.000020). `status` `accruing`, `source`
`reported`, one `machine` line.

**Metered-usage month.** `usedCents` 1 → 1 (the $500 plan's credit covers the charge; the cents
surfaces are coarser than the records). `byType.storage.seconds` kept accruing for paused disk
only in the account bucket, as before.

## Verdict

`cost()` equals Maritime's own reported figure and `account_cost` equals the account-wide
`/v1/usage` sum for the window it states. A pause-and-resume writes two interval records and
the second can land after the delete: a per-sandbox cost is final when the row covering the
sandbox's end is in, or the declared settle window has passed — not when the rows currently
visible happen to be closed.

## Limits

Two sandboxes, one day, one account; the resume wake was measured once (~40 s while the control
plane's `state` lagged). `account_cost` equality holds against a direct read of the same
endpoint at the same instant; an open interval elsewhere in the account can grow between two
reads.
