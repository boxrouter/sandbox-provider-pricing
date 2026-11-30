# Luxor's lifetime timer (2026-11-24)

Measured against the BoxRouter internal workspace on 2026-11-24 with short probe sessions (every session labelled
`run=luxor-adapter-<UTC>`, terminated at the end; a listing by the label afterwards returned none).

- A session created with `maxDuration` "30s" had `timeoutAt` = `createdAt` + 30 s. Polling `GetSession` every 2 s,
  the first state other than `RUNNING` was `PAUSING`, 20.9 s after `timeoutAt` (run `luxor-adapter-20261124T050907Z`).
  An earlier set of probes the same day saw the pause up to about 64 s after `timeoutAt`. The timer is checked in a
  sweep that runs about once a minute, so a lifetime is late by up to about a minute.
- At the timer Luxor pauses the session (it does not terminate it). A paused session keeps its files and memory and
  its `timeoutAt` stops counting; `ExtendSession` adds its duration to `timeoutAt`.
- A sticky session (`sticky: true`) has no timer: its `timeoutAt` is `9999-12-31T23:59:59Z` and `ExtendSession` is
  refused with `failed_precondition`.
- The workspace caps `maxDuration` at 7200 s: an ask of 7 days or 1 year ended at 7200 s, with a warning.

Consequence for the package: Luxor's own timer neither destroys at the end nor ends on time, so the declaration
says `lifetime_timer.enforced_by: router` and `at_end: destroyed`. Cloud's reaper destroys the session at its
lifetime, and the session carries a 120 s native timeout as a backstop (a sticky session where the lifetime plus 120 s
is more than 7200 s).
