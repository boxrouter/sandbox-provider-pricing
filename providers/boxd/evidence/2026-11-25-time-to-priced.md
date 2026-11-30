# Time-to-priced for a destroyed Boxd sandbox, read through Cloud

**Date:** 2026-11-25. **Provider:** boxd. **Result:** 5 of 5 sandboxes had a priced cost
(`calculated`) 1,386 to 1,387 s after the destroy call returned — between the 1,288 s read and
the 1,370 s scheduled read that landed each figure. The figure was not final; Cloud's next
scheduled read kept it revisiting. Under boxd's declared `cost_final_within_seconds` of 3,600 s,
that leaves the `cost chain` check its declared room; the old 3,300 s bound already failed a
sandbox whose record had not completed (`preflight3-20261125`, 10 reads, all "provider did not
report").

## Question

`bench preflight`'s `cost chain` gave boxd 3,300 s — `after_s` plus three 15-minute cycles —
but boxd declares a 3,600 s ceiling (`cost_final_within_seconds`, `sps-provider-boxd`
`facts.py`), and a production smoke failed at 3,300 s while the record was still incomplete.
How long after destroy does a boxd sandbox's cost actually become priced through Cloud?

## Method

- **Sandboxes:** 5 created through a local Cloud (`bx-cloud`, `--providers boxd`) on the shared
  boxd account, 2 vCPU / 4 GiB asked as a ceiling, each running `true` x30 (the exec-latency
  shape the cost-chain smoke uses), then destroyed. Created 2026-11-25T22:53:26Z, destroyed
  ~22:53:31Z, each labelled `run=boxdwin-1125`.
- **Reads:** the label-scoped reaper (`BX_CLOUD_REAPER_LABEL_SCOPE=run=boxdwin-1125`) read the
  provider's records on pricing's schedule — first provider read ~15 s after the end, then the
  sooner of `interval_s` and half the sandbox's age. The sandbox cost document was polled every
  15–90 s at the named `next_read_at` times, so a time is the first poll after the read that
  found the record.
- **Limits:** one evening on a lightly loaded account; boxd settles usage records every 15
  minutes, so a destroy's distance to the next settlement tick shifts the answer. The
  2026-11-22 check priced 4 of 4 at 661–799 s; the 2026-11-25 preflight found nothing through
  3,300 s. The declared 3,600 s is the window the check must keep.

## Results

| Trial | Lifetime (s) | First priced (s after destroy) | Label | Total (USD) | Final |
|---|---|---|---|---|---|
| boxdwin-1125-m0 | 8.3 | 1,387.1 | calculated | 0.000016694012 | no |
| boxdwin-1125-m1 | 7.7 | 1,386.4 | calculated | 0.000016594481 | no |
| boxdwin-1125-m2 | 6.9 | 1,387.4 | calculated | 0.000016735404 | no |
| boxdwin-1125-m3 | 7.6 | 1,386.5 | calculated | 0.000002809473 | no |
| boxdwin-1125-m4 | 7.5 | 1,386.5 | calculated | 0.000016008097 | no |

Destroy calls returned 2026-11-25T22:53:31Z; reads found no complete record at +15 s through
+1,288 s; the +1,370 s scheduled read landed each figure (observed at the +1,386 s polls).
Every sandbox was destroyed through Cloud and a label sweep found none left.
