"""Review a local target snapshot without AWS credentials or network calls."""

import argparse
from collections import Counter
import json
from pathlib import Path


def summarize(snapshot):
    """Keep registered targets separate from the group's capacity counters."""
    targets = snapshot["targets"]
    if not isinstance(targets, list):
        raise ValueError("targets must be a list")

    states = Counter()
    healthy_zones = set()
    names = set()
    for target in targets:
        name, zone, state = (target[key] for key in ("name", "zone", "state"))
        if not all(isinstance(value, str) and value.strip() for value in (name, zone, state)):
            raise ValueError("name, zone and state must be nonempty strings")
        if name in names:
            raise ValueError("duplicate target name")
        names.add(name)
        states[state] += 1
        if state == "healthy":
            healthy_zones.add(zone)

    group = snapshot["group"]
    desired, observed = group["desired"], group["observed"]
    if any(type(n) is not int or n < 0 for n in (desired, observed)):
        raise ValueError("capacity values must be nonnegative integers")

    return {
        "registered": len(targets),
        "states": dict(states),
        "healthy_zones": sorted(healthy_zones),
        "desired": desired,
        "observed": observed,
        "capacity_shortfall": max(0, desired - observed),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path, help="Local JSON file with target aliases")
    args = parser.parse_args()
    try:
        snapshot = json.loads(args.snapshot.read_text(encoding="utf-8"))
        report = summarize(snapshot)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(f"Invalid snapshot: {exc}")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
