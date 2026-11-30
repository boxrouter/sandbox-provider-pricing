# Archil observed root filesystem and documented disk limits

**Date:** 2026-11-26. **Provider:** Archil. **Result:** The sandbox exposed a 1,081,101,176,832-byte root filesystem, but public documentation gives no finite root-disk cap for paid plans; keep the managed quote's disk term unbounded.

## Observation

The sandbox's `df` output reports `/dev/mapper/archil-root` mounted at `/` with 1,081,101,176,832 bytes total and 1,025,972,002,816 bytes available. This is one filesystem allocation observed inside one sandbox, not a documented provider limit.

## Public documentation

- [Sandbox introduction](https://docs.archil.com/compute/sandboxes/introduction) describes the root filesystem as a durable Archil disk but does not state a maximum size.
- [Limits](https://docs.archil.com/reference/limits) lists a 1 PiB maximum file size and other disk limits, but no total disk or root-filesystem capacity.
- [Billing](https://docs.archil.com/administration/billing) lists a 10 GB maximum disk for Free and unlimited disk size for Developer, Team and Enterprise plans. It describes storage as a separately billed meter. Since the managed account's plan is not established here, the Free-plan cap cannot be applied; the paid-plan size is unlimited, so this evidence does not bound the managed disk term.

## Verdict

Keep Archil's disk coverage `unbounded`. The `df` allocation does not establish a provider cap, and the published page states no finite per-disk maximum on paid plans. Record it as an observation only; do not use it as the maximum in a managed quote.
