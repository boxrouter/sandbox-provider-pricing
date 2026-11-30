# Time to a priced cost for a working Sailbox, read through Cloud

**Date:** 2026-11-25. **Provider:** Sail. **Result:** Three Sailboxes that each ran ~9 s of real exec work were priced `reported` on the first scheduled provider read, 604 to 617 s after their destroy returned — the record and its figure were complete but withheld until final. Verification under the change (`cost chain` on local bx-cloud) priced `reported 0.00002118` 149 s after destroy, on the +120 s read. Two gates had stacked the priced read at the window's edge: the first provider read was `after_s` 600, leaving one read inside the 630 s bound, and `spec_cost` withheld every `final: false` report outright, so even an early read could not count Sail's complete accruing figure. `after_s` is now 120 s, the Sail report's spend lines carry their real `interval_end`, and Sail's rule takes an accruing report once its lines cover the sandbox's life (`accruing_when_covered`); `final_after_s` stays 630 s (the declared `cost_final_within_seconds` 600 s, which the day's measurements confirmed, plus the spec's 30 s grace).

## Question

Does a Sailbox that ran real work get a spend record Cloud can price inside the declared window, and how soon after its end is it worth a first read? `revisit.after_s` schedules the first provider read; the 2026-11-23 settle-lag evidence (idle Sailboxes, figures stopped moving 31.7 to 180.3 s after the end) was written before any working Sailbox was measured through the whole Cloud path, and before `after_s` was set to wait out the whole declared window.

## Method

- Local `bx-cloud` (this checkout, `d25dd134c3`) on port 18001, providers `sail`, with `BX_CLOUD_REAPER_LABEL_SCOPE=run=sailwin-t5wp` so the reaper's `ProviderCostPass` enrolled destroyed sandboxes carrying the label.
- Three sandboxes created through the Cloud API by `SdkClient` (`bench.client`), the exec-latency smoke's shape: `cpu_min` 2, `memory_min_mib` 4096, `size_is_ceiling`, `lifetime_s` 600, labels `run=sailwin-t5wp`, `trial=<id>`, standard image, class `default`. Each ran `exec true` x100 (9.1-9.3 s of execs, 12.4-13.5 s create-to-destroy) then was destroyed.
- `GET /api/v1/sandboxes/{id}` cost projection re-read until `total` was not null, following `next_read_at`; provider reads land in `sandbox_usage_facts_history` (`kind=provider_cost_report`), read in the local Postgres.
- Command: `provider-slot run sail -- .venv/bin/python <script>` (script creates, execs, destroys and re-reads; run under the sail provider slot).

## Results

| # | Cloud id | Sailbox id | Ran, create returned to destroy returned (s) | Execs (s) | First provider read (s after end) | Priced (s after destroy returned) | Cost (USD) |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 01a21420-eb55-8001-8275-86de83dd597a | sb_d3391ba6-1672-4e04-b76c-a8444790fb74 | 13.5 | 9.1 | 604.4 | 616.2 | 0.000024814 |
| 2 | 01a21420-eafd-8001-a294-9fe5edd508ac | sb_2575679b-616d-4263-b168-63ce83668d55 | 12.6 | 9.1 | 604.4 | 616.5 | 0.000024807 |
| 3 | 01a21420-e982-8001-b537-c30e61c1f593 | sb_67766e15-4c54-4d82-adf2-4c89a5a124f1 | 12.4 | 9.3 | 604.4 | 616.5 | 0.000020587 |

- Provider reads landed at 19:24:04Z (604 s after the destroys at ~19:14:00Z, the `after_s` 600 schedule) and again at 19:24:35Z (the `final_after_s` boundary read, which confirmed the same figures). Both reads found complete spend lines: used cpu, memory and disk seconds and `cost_usd_nanos` for each Sailbox — a sandbox that runs execs is metered and priced, not a zero and not absent.
- Every earlier projection read (0 to 601 s) reported `held_back_by`: "did not report the cpu time used / the sandbox's size / the billed time / the number of creations" — the same findings the production failure printed. They mean only that no provider read had run yet, not that the record was missing.
- The read schedule: the pass enrolls the first provider read at end + `after_s`; while the projection is unknown the following reads come at min(next policy read, now + max(15 s, since_end/2)). At `after_s` 600 the reads inside the 630 s bound were exactly two, at 600 and 630.
- Production failure (same day, `light-preflight-20261125T1816Z`, `preflight-20261125.log` line 57): `cost chain sail` FAILed `unknown after 630 s of destroy` with the four "did not report" findings. Its sandbox ran the exec-latency smoke (18.5 s of exec `true` x100, real billable work — this run's figures confirm the shape meters). The +600 s read was its only look inside the bound; the spend record was either not yet present or the read ran late, and the 630 s read races the bound itself.
- Local `cost chain sail` on the unchanged declaration passes (`reported 0.00002 (not final, ~604 s after destroy)` per sandbox), as it did on 2026-11-24 (`reported 0`, 629 s): a pass and a fail are both inside the schedule today's shape allows, because the outcome rests on a single read landing right.
- Second gate found during verification (same day, local bx-cloud on the changed declaration): with `after_s` 120 the +125 s read already found the complete figure ($0.0000229, spend lines present), yet the projection stayed `unknown` for the whole 630 s. `spec_cost` returned early on `final: false` regardless of completeness, and the adapter's spend lines reported `interval_end: null` while the amount accrued, which failed coverage on its own. Both fixes together priced the next sandbox at 149 s: the adapter now reports the terminated Sailbox's real `interval_end` (its `updated_at`, the interval's fixed end) while the line stays not-final, and `spec_cost`'s `accruing_when_covered` lets Sail's rule count the provider's own figure once the lines cover the sandbox's life. A sandbox with a complete record prices at the first read past `after_s`; the same record still settles to `final` at the 630 s boundary read.

## Verdict

The declared final time is right: every working Sailbox had a complete spend record by the 604 s read, matching the 2026-11-23 evidence (settled by 180.3 s). The flaw was two stacked gates, each able to push the priced read to the window's edge: `after_s` 600 waited out the whole declared window and left one read inside the bound, and `spec_cost` withheld every `final: false` figure while the adapter's open `interval_end` failed coverage. `after_s` is now 120 s, the spend lines carry the Sailbox's real interval end, and Sail's rule counts an accruing report whose lines cover the sandbox's life: the first read lands where the settle-lag median already sits, and the unpriced reads that follow (180, 270, 405, 607, 630 s) retry inside the bound instead of after it. A sandbox priced on its first read still costs two provider reads in all (the priced read, then the `final_after_s` confirm), the same as before.

## Limits

3 Sailboxes, one organization, one region, one morning; the record's own landing time inside the 600 s before the first read is not bounded by this run (the settled-by-180.3 s figure is the 2026-11-23 evidence on idle Sailboxes). A record that lands after the declared 600 s still fails the check; nothing here suggests that happens.
