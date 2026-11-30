# Archil whole-minute usage increments

**Date:** 2026-11-26. **Provider:** Archil. **Result:** The two observed running intervals are consistent with rounding each interval up to a whole minute; this run cannot establish every duration or exact billing edge.

## Question

Does Archil's per-sandbox usage report increment vCPU-hours and GiB-hours in whole-minute units for partial running minutes?

## Method

The recorded run used 1 vCPU and 2,048 MiB. The provider's running record gives `running_at` 01:02:17.006179Z and its paused record gives `finished_at` 01:04:39.687755Z, an interval of 142.682 seconds. The run's recorded resume event was 01:07:10.989476Z and deletion event was 01:07:31.605453Z, about 20.616 seconds apart; an exact provider resume time was not captured.

## Results

| Interval | Observed elapsed time | Reported increment | Equivalent billed time |
| --- | ---: | ---: | ---: |
| Running to pause | 142.682 s | 0.050000 vCPU-h; 0.100000 GiB-h | 180 s |
| Recorded resume event to deletion | about 20.616 s | 0.016667 vCPU-h; 0.033333 GiB-h | 60 s |

## Verdict

Both intervals are consistent with ceiling each active interval to a one-minute unit. The first interval accumulated three minutes; after resume the totals increased by one more minute. The endpoint's six-decimal quantities cannot identify a more precise billing edge.

## Limits

This is one run and the exact resume/start and deletion/end billing edges were not captured. It does not establish the rule for all durations, sub-minute starts, failed creation, or plan types. The separate approximately 80-second observation described in the task brief is not part of this raw evidence file.
