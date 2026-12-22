#!/usr/bin/env python3
"""ANVAYA design reference — the grant floor.

The model is not in this file. That is the point.
An agent may propose a read. This function disposes.
The tower writes the decision down. This function stays pure so the rule
can be tested without a database and without a prompt.

Outcomes:
  allow-platform  the state operator, not a member of every department
  allow-owner     the caller's own dataset, no grant required
  allow-grant     some other department, and only while the grant lives
  deny            everything else, including an expired or revoked grant
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class Caller:
    department: str
    platform: bool = False


@dataclass(frozen=True)
class Dataset:
    name: str
    department: str


@dataclass(frozen=True)
class Grant:
    caller_department: str
    dataset_name: str
    expires: datetime
    revoked: bool = False


def decide(
    caller: Caller,
    dataset: Dataset,
    grants: list[Grant],
    now: datetime,
) -> str:
    """Return one outcome. Ignore anything the agent claims about itself."""

    if caller.platform:
        return "allow-platform"
    if caller.department == dataset.department:
        return "allow-owner"
    for grant in grants:
        alive = (not grant.revoked) and grant.expires > now
        same_edge = (
            grant.caller_department == caller.department
            and grant.dataset_name == dataset.name
        )
        if same_edge and alive:
            return "allow-grant"
    return "deny"


def _demo() -> None:
    now = datetime(2026, 12, 22, tzinfo=timezone.utc)
    health_file = Dataset("facilities", "health")
    police = Caller("police")
    health = Caller("health")
    platform = Caller("platform", platform=True)
    live = Grant("police", "facilities", datetime(2026, 12, 31, tzinfo=timezone.utc))
    dead = Grant("police", "facilities", datetime(2026, 12, 1, tzinfo=timezone.utc))
    revoked = Grant(
        "police",
        "facilities",
        datetime(2026, 12, 31, tzinfo=timezone.utc),
        revoked=True,
    )

    cases = [
        ("owner", decide(health, health_file, [], now)),
        ("no grant", decide(police, health_file, [], now)),
        ("live grant", decide(police, health_file, [live], now)),
        ("expired", decide(police, health_file, [dead], now)),
        ("revoked", decide(police, health_file, [revoked], now)),
        ("platform", decide(platform, health_file, [], now)),
    ]
    for label, outcome in cases:
        print(f"{label:12} {outcome}")


if __name__ == "__main__":
    _demo()
