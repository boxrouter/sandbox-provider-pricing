# `execution_time` against E2B's lifecycle event timestamps

**Date:** 2026-11-30. **Provider:** E2B. **Result:** On one sandbox, `execution_time` was within 1 ms
of the time between the run's two events, both in a run ended by a pause and in a resumed run with a
snapshot taken during it. This does not show which figure E2B bills.

## Question

Each paused or killed event states the run's `execution_time` in milliseconds. These rules had said
that `execution_time` can under-report after a snapshot. Does it differ from the time between the
event that started the run and the event that ended it?

## Method

- **Sandbox:** one, 2 vCPU and 512 MiB, E2B's default template, created through BoxRouter's adapter
  for E2B.
- **What we did:** create, wait 30 s, pause, wait 30 s, resume, wait 15 s, take a snapshot of the
  running sandbox (memory and files), wait 15 s, destroy.
- **The provider's figures:** the sandbox's events from the events API
  (`GET /events/sandboxes/{id}`): `created`, `paused`, `resumed`, `checkpointed` and `killed`, and the
  `execution` object of the `paused` and `killed` events.
- **Cleanup:** the sandbox was destroyed and the snapshot deleted, and a final listing by the run's
  label found neither.

## Results

| Run | `execution_time` (s) | Start event to end event (s) | Difference (ms) | `started_at` to end event (s) |
| --- | ---: | ---: | ---: | ---: |
| `created` to `paused` | 30.854 | 30.854132 | -0.13 | 31.674208 |
| `resumed` to `killed`, snapshot during it | 30.596 | 30.596543 | -0.54 | 31.454465 |
| Total | 61.450 | 61.450675 | -0.68 | 63.128673 |

- The snapshot did not start a new run: the `killed` event's `started_at` was the resume's, and its
  `execution_time` covered the whole run.
- `started_at` is stated in whole seconds, 0.8 to 0.9 s before the event that started the run, so the
  time from `started_at` is longer than the run.

## Verdict

- `execution_time` and the time between the run's events agree to within 1 ms here, including across
  a snapshot. The time from `started_at` does not.
- E2B's [changelog](https://docs.e2b.dev/changelog) entry of 2026-10-12 (`0535e35`) reads "Fixed
  lifecycle events reporting the wrong execution start time after a snapshot of a running sandbox."
  We did not observe the behaviour before that fix.

## Limits

- One sandbox, one account, one pause and one snapshot. A files-only snapshot was not run.
- Nothing was compared with a billed figure: E2B states none for a sandbox.
