# Archil pause, deletion and usage stability

**Date:** 2026-11-26. **Provider:** Archil. **Result:** Usage stayed unchanged through 150 seconds paused and 180 seconds after deletion; the sandbox GET and a never-existing usage GET returned 404.

## Question

Does reported compute usage stop increasing while paused, and how long does the post-delete usage record remain stable in this run?

## Method

The recorded 1-vCPU, 2,048-MiB sandbox was paused at 01:04:40Z, resumed at 01:07:10Z, and deleted at 01:07:31Z. The usage endpoint was read immediately and after 150 seconds paused, then at deletion and roughly +30, +90 and +180 seconds after deletion. Times and raw responses are in `2026-11-26-usage-run.json`.

## Results

| Read | vCPU-hours | GiB-hours | Cost USD |
| --- | ---: | ---: | ---: |
| Immediately after pause | 0.050000 | 0.100000 | 0.004750 |
| 150 s after pause | 0.050000 | 0.100000 | 0.004750 |
| Immediately after deletion | 0.066667 | 0.133333 | 0.006333 |
| About 180 s after deletion | 0.066667 | 0.133333 | 0.006333 |

After deletion, GET `/api/sandboxes/{id}` returned 404 while GET `/api/sandboxes/{id}/usage` continued returning 200 with the same total. A usage GET for an ID that never existed returned 404.

## Verdict

This run shows no further usage growth in the two reads spanning the paused interval, and no change across the post-delete reads through approximately 180 seconds. It supports retaining the existing 150-second revisit threshold (120 seconds declared by the adapter plus the spec's 30-second grace), while `unverified_default: true` remains because this is one run.

## Limits

One sandbox, one account and one sequence of pause, resume and delete. The evidence does not locate the exact metering stop edge or establish settlement timing for other durations, account plans, or end paths.
