# Archil Pricing & Billing

Source: https://docs.archil.com/administration/billing
Retrieved: 2026-11-24

> These rates apply to Developer and Team. Enterprise pricing is custom, and Free’s included usage remains free within its caps.

| Resource | Rate |
| --- | --- |
| Sandbox CPU | $0.055 / vCPU-hour |
| Sandbox memory | $0.020 / GiB-hour |
| Data transfer out of Archil | $0.07 / GB |

> Compute is metered on the vCPUs and memory a running sandbox is allocated, sampled each minute, whatever the sandbox actually uses.

> Stopping or pausing a sandbox stops compute charges; its disk data remains subject to storage pricing.

> `GET /api/sandboxes/{sid}/usage` returns a sandbox’s vCPU-hours, GiB-hours, and their cost since it was created.
