#!/usr/bin/env python3
"""ANVAYA design reference — placement inside a ceiling.

Devices are a pool. Ceilings belong to departments.
A job takes the cheapest free device that can hold it without pushing the
caller over its approved GPU share.

If nothing fits, the job waits. Waiting is success of the rule.
The remainder on another department's ceiling is not spare capacity.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Device:
    name: str
    free_gpu: int
    cost: int  # lower is cheaper; the pool prefers a cheap fit


@dataclass(frozen=True)
class Job:
    department: str
    gpu: int
    used: int  # already consumed against this department's ceiling
    ceiling: int


def place(job: Job, pool: list[Device]) -> str:
    """Return a device name, or 'wait'. Never a device paid for by someone else."""

    if job.used + job.gpu > job.ceiling:
        return "wait"
    fits = [device for device in pool if device.free_gpu >= job.gpu]
    if not fits:
        return "wait"
    chosen = min(fits, key=lambda device: (device.cost, device.name))
    return chosen.name


def _demo() -> None:
    pool = [
        Device("small-a", free_gpu=1, cost=1),
        Device("large-b", free_gpu=4, cost=8),
    ]
    jobs = [
        ("fits the cheap device", Job("health", gpu=1, used=0, ceiling=2), pool),
        ("needs the dearer device", Job("health", gpu=4, used=0, ceiling=4), pool),
        ("over its own ceiling", Job("police", gpu=1, used=2, ceiling=2), pool),
        (
            "no device has room",
            Job("revenue", gpu=2, used=0, ceiling=4),
            [Device("small-a", free_gpu=1, cost=1), Device("large-b", free_gpu=1, cost=8)],
        ),
    ]
    for label, job, devices in jobs:
        print(f"{label:28} {place(job, devices)}")


if __name__ == "__main__":
    _demo()
