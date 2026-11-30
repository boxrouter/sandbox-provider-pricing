# Archil reported usage cost versus list rates

**Date:** 2026-11-26. **Provider:** Archil. **Result:** Each recorded cost matches the endpoint's vCPU-hours and GiB-hours at the rates it returned; this single run does not establish how a discounted account is treated.

## Question

Does the per-sandbox usage endpoint's reported cost match its reported quantities multiplied by the published vCPU and memory rates?

## Method

- One sandbox in `aws-us-east-1`, allocated 1 vCPU and 2,048 MiB, using `python:3.14-slim@sha256:cad9a2c871761c413caa6fdd6441c783451e740a48aaeba60ae62a8b53525ef6`. Whether the image was cold or cached is not recorded.
- The raw run is `2026-11-26-usage-run.json`; the usage endpoint was read while running, while paused, and after deletion. The run did not capture API request send/return timestamps or the account plan.
- The endpoint reported $0.055 per vCPU-hour and $0.020 per GiB-hour, matching the published [billing rates](https://docs.archil.com/administration/billing). Calculation: `vcpu_hours × 0.055 + memory_gib_hours × 0.020`; results below are rounded to six decimal places as in the API response.

## Results

| Read | vCPU-hours | GiB-hours | Calculated USD | Reported USD |
| --- | ---: | ---: | ---: | ---: |
| Running, 01:02:18Z | 0.016667 | 0.033333 | 0.001583 | 0.001583 |
| Running, 01:03:33Z | 0.033333 | 0.066667 | 0.003167 | 0.003167 |
| Running, 01:04:38Z | 0.050000 | 0.100000 | 0.004750 | 0.004750 |
| After resume and deletion, 01:07:31Z | 0.066667 | 0.133333 | 0.006333 | 0.006333 |
| Final read, 01:10:32Z | 0.066667 | 0.133333 | 0.006333 | 0.006333 |

## Verdict

The reported cost matches the endpoint's own quantities and rates at every recorded point, which supports `reported_at_list_price: true` for this run. The first three reads also match the public list prices. This does not establish whether a discounted account would receive list rates or its negotiated rates.

## Limits

One 1-vCPU, 2-GiB run; plan and account-rate status were not recorded. The API rounds quantities and cost, so arithmetic is compared at six decimal places. This check covers compute usage only, not storage, egress, taxes, credits, or plan minimums.
