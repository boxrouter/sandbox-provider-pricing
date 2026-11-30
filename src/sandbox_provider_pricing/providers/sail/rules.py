# SPDX-FileCopyrightText: BoxRouter, Inc.
# SPDX-License-Identifier: Apache-2.0
"""Sail: the spec's cost lines, the provider's own figure.

Sail's spend API (`GET /sailboxes/spend`) reports each Sailbox's usage and cost in its own
figure; the in-process provider states it as one `reported` line. Without a record in the spec's
shape the cost stays waiting, then unknown, never a list-price estimate.
"""

from sandbox_provider_pricing.types import BillableUsage, Document, Evidence
from sandbox_provider_pricing.usage import spec_cost, waiting_for_record


def billable(
    evidence: Evidence,
    billing: Document,
    *,
    as_of: str | None = None,
    **_: object,
) -> BillableUsage:
    # `accruing_when_covered`: Sail's spend record for an ended Sailbox covers its whole
    # interval from the first read that finds it, while its amount may still settle for the
    # declared 600 s, so waiting for `final` pushed a priced read to the window's edge
    # (evidence/2026-11-25-time-to-priced.md). The cost is still not final until then.
    priced = spec_cost(evidence, billing, as_of=as_of, accruing_when_covered=True)
    return waiting_for_record(evidence, billing, as_of=as_of) if priced is None else priced
