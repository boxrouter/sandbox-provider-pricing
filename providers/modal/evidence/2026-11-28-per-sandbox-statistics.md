# A sandbox's own statistics against the hourly App bill

**Date:** 2026-11-28. **Provider:** Modal. **Result:** a sandbox's statistics state its compute
cost, equal to its bill for CPU and memory. They leave out network egress. They settle within
half a minute of the sandbox's end.

## Question

Modal's billing report is kept per App and hour. Does the cost in one sandbox's statistics
(`Sandbox._experimental_stats()`, Python SDK 1.6.4) equal what Modal bills for it, and when is it
final?

## Method

- An internal workspace at list rates. Probe sandboxes on both runtimes (gVisor and VM), some
  alone in an App and some sharing one, with lifetimes from 0.25 s to about 100 s.
- 300 earlier sandboxes that each had an App of their own (150 created on 2026-11-24 and 150 on
  2026-11-27), read between 1 and 4 days after they ended, against the billing report.
- 41 sandboxes of 0.25 to 60 s read repeatedly from their end to 360 s after it.
- Every App of 2026-11-01 to 2026-11-28 that held one sandbox, from the billing report: the share
  of each bill that is network egress.

## Results

| Question | Observed |
| --- | --- |
| CPU and memory, 300 sandboxes | Each equals the App's row within $0.00000002 |
| Network egress, same 300 | 173 App bills had an egress row; no statistics figure holds it. The sum of the figures was 0.12% (11-24) and 0.41% (11-27) below the bills; one sandbox was 54% below |
| Egress over the month | 6,224 sandboxes, $18.61 billed, $0.29 egress (1.6%). Median share 0; above 1% for 193 sandboxes, above 10% for 27, above 50% for 16, at most 93% |
| Shared App | Three sandboxes' figures add up to their App's bill exactly; 30 add up to within $0.00000001 |
| Very short sandbox | A 0.25 s sandbox has a figure equal to its bill |
| When final, 41 sandboxes | Unchanged from the read 15 s or 20 s after the end through 360 s. Before about 15 s the figure of a short sandbox is empty or partial |
| Request and use | A sandbox that used more than its CPU request was billed the used core-seconds |
| After the App is stopped | Same figure |
| Splitting an App's bill by sandbox tag | Not possible: the report's tags are App tags |

## Verdict

A sandbox's statistics are Modal's own figure of its compute cost and match the bill. They are
not its whole bill: network egress is only on the App's rows, so in an App that many sandboxes
share it cannot be assigned to one of them.

## Limits

One workspace at list rates, so a negotiated rate is untested. No GPU sandbox. Egress was Modal's
reported amount before the workspace's included allowance. The method is marked experimental by
Modal, and retention past 4 days is untested.
