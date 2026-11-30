# SPDX-FileCopyrightText: BoxRouter, Inc.
# SPDX-License-Identifier: Apache-2.0
"""Luxor: the spec's cost lines when a provider states them, else waiting and then unknown.

Luxor exposes no per-session usage or cost record (the control plane decoded from the SDK's
protobuf messages, the data plane and the docs, read 2026-11-24), so no cost is known today. A cost
in the spec's shape is read as it comes; without one the cost stays waiting, then unknown, never a
list-price estimate.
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
    priced = spec_cost(evidence, billing, as_of=as_of)
    return waiting_for_record(evidence, billing, as_of=as_of) if priced is None else priced
