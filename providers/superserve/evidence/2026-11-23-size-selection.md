Superserve size selection probe. Recorded: 2026-11-23, account INTERNAL (team
ebf2b43b-f426-4007-940c-f84f4f806a66), `provider-slot run superserve-internal`.
Responses below are verbatim bodies with ids kept (they are non-secret), access tokens
and routing hints dropped.

## Account plan — `GET /billing/plan` → 200

```json
{"effective_limits": {"max_concurrent": 20, "max_vcpu": 2, "max_memory_mib": 4096,
 "max_disk_mib": 8192, "max_templates": 10},
 "entry_state": "active", "pending_change": null,
 "period": {"start": "2026-11-23T17:14:50Z", "end": "2026-12-23T17:14:50Z"},
 "plan": null, "pro_checkout": {"first_paid_pro_cycle": false, "accepted": false}}
```

`plan: null` is the legacy PAYG admission (`/billing/capabilities` →
`admission_source: "legacy"`, `pricing_version: "legacy"`, `checkout_available: false`,
`portal_available: true`, `subscription_status: "active"`, `trial_ended: true`).
The effective limits match the documented Free tier: 2 vCPU / 4 GiB / 8 GiB.

## Above-plan asks refuse at template build — `POST /templates` → 400

```json
{"vcpu": 4, "memory_mib": 8192, "disk_mib": 8192}
→ {"error": {"code": "bad_request",
   "message": "vcpu must be 1-2 (your team's limit); contact support@superserve.ai for higher"}}

{"vcpu": 2, "vcpu_max": 4, "memory_mib": 2048, "memory_max_mib": 8192, "disk_mib": 8192}
→ {"error": {"code": "bad_request",
   "message": "vcpu_max must be at most 2 (your team's limit); contact support@superserve.ai for higher"}}
```

So this account can build neither a bigger fixed template nor a range that reaches above
2 vCPU; the memory ceiling is likewise 4096 MiB (`effective_limits.max_memory_mib`).

## Size selection on the default template — `POST /sandboxes` → 400

```json
{"vcpu": 4, "memory_mib": 8192}   (no from_template → superserve/base)
→ {"error": {"code": "bad_request",
   "message": "vcpu selection requires a template built with a CPU range"}}
```

The system template carries no range, so any `vcpu`/`memory_mib` on a base create 400s.

## Within-plan range template — works

`POST /templates` `{vcpu: 1, vcpu_max: 2, memory_mib: 2048, memory_max_mib: 4096,
disk_mib: 8192}` → 202 `status: "building"`, `placement: {"cloud": "gcp",
"region": "us-east4"}`; `GET /templates/{id}` → `"ready"` after ~18 s. The template
record echoes `vcpu`, `vcpu_max`, `memory_mib`, `memory_max_mib`, `disk_mib`.

- `POST /sandboxes` `{from_template, vcpu: 2, memory_mib: 4096}` → 201:
  `"vcpu_count": 2, "memory_mib": 4096` and **no** `vcpu_max`/`memory_max_mib` — both
  dimensions fixed at the pick.
- `{from_template, memory_mib: 4096}` (vcpu omitted) → 201:
  `"vcpu_count": 1, "memory_mib": 4096, "vcpu_max": 2` — the unchosen dimension keeps
  its range (growable). A caller that selects must send **both** fields or the other
  dimension stays growable.
- `{from_template, memory_mib: 1024}` → 400:
  `"memory_mib must be within the template range of 2048-4096 MiB in 2 MiB steps from
  the minimum"`.
- `{from_template, vcpu: 1, memory_mib: 2048}` (floor) → 201 `"vcpu_count": 1`.

All probe sandboxes and both probe templates carried `metadata.run`/`spsprobe-` labels
and were deleted; `GET /sandboxes?metadata.run=…` returned `[]` after each probe.

## What this means for billing data

Usage stays provider-sourced (`GET /billing/usage/summary|details` per-sandbox figures,
see `2026-11-22-usage-api.md`); a selected size changes the sandbox's reported
`vcpu_count`/`memory_mib`, which the usage rows carry. Plan-capacity note for adapters:
`effective_limits` is the authoritative per-account ceiling — declare at most that, and
a ranged create must send both `vcpu` and `memory_mib`.
