# SPDX-FileCopyrightText: BoxRouter, Inc.
# SPDX-License-Identifier: Apache-2.0
"""Archil: the spec's cost lines, the provider's own figure.

Archil's usage endpoint (`GET /api/sandboxes/{sid}/usage`) reports a sandbox's vCPU-hours,
GiB-hours and their cost at the account's rates; the in-process provider states it as one
`reported` line. Without a record in the spec's shape the cost stays waiting, then unknown,
never a list-price estimate.
"""

from datetime import datetime

from sandbox_provider_pricing.types import BillableUsage, Document, Evidence
from sandbox_provider_pricing.usage import spec_cost, waiting_for_record


def billable(
    evidence: Evidence,
    billing: Document,
    *,
    as_of: str | None = None,
    ended_at: datetime | None = None,
    **_: object,
) -> BillableUsage:
    priced = spec_cost(evidence, billing, as_of=as_of, observed_end=ended_at)
    return waiting_for_record(evidence, billing, as_of=as_of) if priced is None else priced
