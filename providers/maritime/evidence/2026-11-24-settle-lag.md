# Settle lag of the per-sandbox usage record

**Date:** 2026-11-24. **Provider:** Maritime. **Result:** The per-sandbox record of each of 13 sandboxes of 5 to 120 s running lifetimes stopped changing 6.7 to 16.1 s after the end (median about 11 s); `costSoFarUsd` on the sandbox object read `0.000000` at the moment a delete returned and reached the final figure in the same window. The declared window is 120 s.

## Question

How long after a sandbox ends does `GET /v1/usage?from=&to=&sandbox=` (and `costSoFarUsd` on `GET /v1/sandboxes/{id}`) keep changing? The billing page says only that machines are "billed per second at their hourly rate while awake, with no minimum". The spec needs `limits.cost_final_within_seconds`, a bound after which the figure never changes.

## Method

- Sandboxes: 13 in one run (`bx-mcost-lag-1124t040441`, created 2026-11-24 04:04Z), each labelled `bx_run=bx-mcost-lag-1124t040441`, idle (no workload), the default image. Endings: 11 ended by `DELETE /v1/sandboxes/{id}` at lifetimes of 5, 10, 20, 30, 45, 60, 90 and 120 s (size small, 2 vCPU / 4 GB / 12 GB), 30 s at a custom 1 vCPU / 2048 MiB / 5 GB and 30 s at medium (4 vCPU / 8 GB / 50 GB); one paused with `POST /v1/sandboxes/{id}/pause` after 25 s and deleted about 55 s later; one killed by its own `timeLimitSeconds: 60`; one killed by `idleTimeoutSeconds: 60, onIdle: kill`.
- Reads: one poller read `GET /v1/usage?from=<create minute>&to=<now>&sandbox=<id>` and `GET /v1/sandboxes/{id}` for every sandbox about every 5.5 s from before the first end until 60 s after the last observed change. The `sandbox=` filter was verified on one case before the run. No read was refused; about 14 calls per 5.5 s stay under the API's rate limit.
- A record counts as settled at the first poll whose set of `(startedAt, endedAt, costUsd)` rows equals every later poll's. The lag for API deletes is measured from the moment the delete returned on our clock; for provider-initiated kills, which we cannot time from the inside, it is measured from the record's own `endedAt` (a floor: the kill precedes the record's end by at most about a second, and the measured lag stays small either way).
- Times are ours except the record's own figures, which are Maritime's. The series of changes is in `2026-11-24-settle-lag.json`.

## Results

Offsets are seconds after the delete returned, or after the usage record's own `endedAt` for the provider kills. "First record" is when the sandbox first had a usage row (negative: while it still ran). "Final" is when the figure reached the value it kept for the rest of the run.

| # | Ending | Size | Life (s) | Create call (ms) | First record (s) | Usage record final (s) | costSoFarUsd final (s) | Final costUsd |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | delete at 5 s | small | 6.3 | 2670 | -1.0 | 12.1 | 12.3 | 0.000040 |
| 2 | delete at 10 s | small | 10.9 | 1940 | -5.3 | 16.0 | 16.1 | 0.000070 |
| 3 | delete at 20 s | small | 21.3 | 1549 | -15.9 | 11.8 | 12.2 | 0.000130 |
| 4 | delete at 30 s | small | 30.9 | 1893 | -26.5 | 8.7 | 9.0 | 0.000190 |
| 5 | delete at 45 s | small | 46.0 | 2492 | -42.9 | 11.9 | 12.5 | 0.000281 |
| 6 | delete at 60 s | small | 60.7 | 1509 | -57.2 | 10.3 | 10.8 | 0.000372 |
| 7 | delete at 90 s | small | 91.1 | 943 | -87.6 | 12.4 | 6.5 | 0.000554 |
| 8 | delete at 120 s | small | 120.8 | 1080 | -118.1 | 7.3 | 8.1 | 0.000739 |
| 9 | delete at 30 s | custom 1 vCPU / 2 GiB / 5 GB | 31.1 | 11232 | -26.0 | 8.9 | 10.6 | 0.000094 |
| 10 | delete at 30 s | medium | 31.9 | 1334 | -30.6 | 11.0 | 5.5 | 0.000388 |
| 11 | pause at 25 s, delete after | small | 79.7 (25.7 running) | 1207 | -78.9 | -43.7 | 2.7 | 0.000157 |
| 12 | `timeLimitSeconds` kill at 60 | small | 60.4 (record) | 1286 | -53.5 | 7.9 | 8.8 | 0.000369 |
| 13 | `onIdle: kill` at 60 | small | 60.6 (record) | 1340 | -54.7 | 6.7 | 7.7 | 0.000371 |

Across the 13: every running sandbox had a usage row before it ended (the earliest record appeared 1.0 s before the delete returned for the 5 s life, up to 118 s before for the 120 s life); the record's `costUsd` grew during the run and settled 6.7 to 16.0 s after the end. `costSoFarUsd` behaved the same, with two traps: a `GET` of the deleted sandbox in the same second the delete returned showed `state: ended` with `costSoFarUsd` `0.000000` in 10 of 11 cases (it reached the final figure seconds later), and while the paused sandbox was in `pausing` it also read `0.000000` before returning to the accrued figure.

The paused case is case 11: its usage response held exactly one record, for the 25.67 s running interval; the about 53 s from pause to delete produced no second row and no disk charge row. A resume with the pre-pause secret answered 401 (`unauthenticated`): pausing rotates the sandbox's data-plane secret.

## Verdict

Maritime's per-sandbox usage record settled within 16.1 s of the end in every measured sandbox, deletes and provider kills alike. `cost_final_within_seconds` is declared at 120 s, 7.5 times the longest observed lag, because 13 samples from one account in four minutes do not bound a tail and a wrong `final` is a wrong price. A record read while the sandbox still runs is partial and marked `accruing`; `costSoFarUsd` read inside the delete's own second reads `0.000000` and is not the bill.

## Limits

13 sandboxes, idle, one account, one region, one four-minute window on one day; the devbox clock and the 5.5 s poll interval add seconds to each offset. Whether a heavily loaded account or an hours-long sandbox reports later is not measured. Whether a settled record can move afterwards is not shown (see the open question in `billing.yaml`); figures were verified unchanged for 60 s, not for days.
