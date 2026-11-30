# Luxor per-session cost API (2026-11-25)

Production served `SandboxService/GetSessionCost` on 2026-11-25 (request `{"sessionId": ...}`), after Luxor enabled it
for the workspace. The answer is `{"cost": {...}}`: `sessionId`, `status` (`SESSION_COST_STATUS_FINAL`, `ACCRUING` or
`UNAVAILABLE`), `totalUsd`, `lines` (`item`, `quantity`, `unit`, `amountUsd`, `startedAt`, `endedAt`), `asOf`,
`billedRunningSeconds` and, when the session was paused, `billedPausedSeconds`. All reads used the INTERNAL key on
sessions labelled `run=luxor-cost-<UTC>` (for example `luxor-cost-20261125T085114Z`); each session was terminated and the active
list was empty afterwards.

## Verdict

- The amounts are Luxor's published list prices times the quantities, so the figure is `reported` at list price on our
  Team workspace (the published rates are the ones the cost used; no discount was visible).
- A final cost is stable and stays readable: session 01a211e2-05bd was read FINAL 25 s after its end and again 17.5 min
  after it (2026-11-25T09:05:53Z); both answers were identical, including `asOf`.
- The fixtures in `providers/luxor/fixtures` come from session 01a211f5-80d8 (2 vCPU, 4 GiB, 25 s billed, label
  `run=luxor-cost-20261125T090709Z`): a read 0 s after the end answered ACCRUING with zero quantities (`no-record`), and
  a read 79 s after it answered FINAL, 0.00115 USD (`best`). 50 vcpu-s x $0.000014 = $0.0007 and 100 GiB-s x
  $0.0000045 = $0.00045 equal the answered amounts.
- The cost turns FINAL 10.6 to 63.0 s after the session ends (12 sessions, below), so the declared
  `cost_final_within_seconds` is 120 and `final_after_s` is 150 (120 s plus the 30 s grace).

## Amounts against list prices

Session 01a211e2-05bd (2 vCPU, 4 GiB, 103 s billed): CPU 206 vcpu-s x $0.000014 = $0.002884; memory 412 GiB-s x
$0.0000045 = $0.001854; total $0.004738. The answer's amounts were `0.002884` and `0.001854`.

Session 01a211e2-06d1 (10 GiB root disk, 103 s billed): the disk line was 515 GiB-s, the 5 GiB above the free 5 GiB
for 103 s, at $0.00000003 = $0.00001545, answered as `0.000015`. Disk is a separate line only above 5 GiB.

Session 01a211e9-ad0d (paused for 56 s after 31 s running): CPU 62 vcpu-s = $0.000868, memory 124 GiB-s = $0.000558,
and a `SESSION_COST_ITEM_PAUSED_STORAGE` line of 112 GiB-s = $0.000009 (the $0.20 per GiB-month storage rate is
$0.0000000772 per GiB-second, 112 x that = $0.0000086, answered rounded to six places). `billedRunningSeconds` 31 and
`billedPausedSeconds` 56. So a paused session is not free: it bills its storage while paused. The paused-storage
quantity is 2 GiB-seconds per paused second.

Amounts are rounded to six decimal places per line, and the total equals the sum of the rounded lines.

## Time until FINAL

Seconds from the terminate call until the first read that said FINAL (reads every 2 s; sessions of 20 to 70 s):
10.6, 17.0, 21.3, 23.2, 23.2, 31.8, 36.4, 40.2, 50.5, 50.6 (paused), 51.5 (paused), 63.0. An ACCRUING answer
before that carried the lines to the read's `asOf`. The tester's `contract.cost_final` row also passed on production.

## What Luxor does not expose

No list call and no workspace-level cost call was found (the `ListSessions` and `GetWorkspaceSandboxUsage` messages
carry no cost), so there is no `cost_batch` and no `account_cost`.
