#!/usr/bin/env python3
"""ANVAYA design reference — the cost ladder.

A question is bound to a department before it is bound to a model.
The cache key includes that department and the policy version. A Health
hit must not satisfy a Police question, even when the words match.

Climb only when the cheaper tier missed, and only when ceiling remains.
A spent ceiling stops the climb. It does not borrow.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Ask:
    department: str
    question: str
    policy_version: str


def cache_key(ask: Ask) -> tuple[str, str, str]:
    """Three parts, all required. Dropping the department is a leak."""

    return (ask.department, ask.policy_version, ask.question)


def route(
    *,
    memory_hit: bool,
    retrieval_hit: bool,
    grant_still_alive: bool,
    ceiling_left: bool,
    small_model_confident: bool,
) -> str:
    """Cheapest sufficient tier. Retrieval dies with the grant that justified it."""

    if memory_hit:
        return "memory"
    if retrieval_hit and grant_still_alive:
        return "retrieval"
    if not ceiling_left:
        return "stop"
    if small_model_confident:
        return "small-model"
    return "large-model"


def _demo() -> None:
    health = Ask("health", "beds free in the district hospital", "grant-7")
    police = Ask("police", "beds free in the district hospital", "grant-7")
    print("same words, different keys:", cache_key(health) != cache_key(police))

    steps = [
        ("cached", dict(memory_hit=True, retrieval_hit=False, grant_still_alive=True, ceiling_left=True, small_model_confident=True)),
        ("rows", dict(memory_hit=False, retrieval_hit=True, grant_still_alive=True, ceiling_left=True, small_model_confident=False)),
        ("grant died", dict(memory_hit=False, retrieval_hit=True, grant_still_alive=False, ceiling_left=True, small_model_confident=True)),
        ("ceiling spent", dict(memory_hit=False, retrieval_hit=False, grant_still_alive=True, ceiling_left=False, small_model_confident=False)),
        ("small model", dict(memory_hit=False, retrieval_hit=False, grant_still_alive=True, ceiling_left=True, small_model_confident=True)),
        ("large model", dict(memory_hit=False, retrieval_hit=False, grant_still_alive=True, ceiling_left=True, small_model_confident=False)),
    ]
    for label, kwargs in steps:
        print(f"{label:14} {route(**kwargs)}")


if __name__ == "__main__":
    _demo()
