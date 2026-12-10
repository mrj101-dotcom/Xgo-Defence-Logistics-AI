#!/usr/bin/env python3
"""
Garland Defence Logistics AI Starter — US$99
NON-WEAPON, NON-COMBAT administrative support only.

Helps with training scheduling, equipment maintenance tracking and
supply delivery planning, using SAMPLE / DEMO data only.

What it does NOT do:
- No weapons, no targeting, no surveillance, no intelligence, no combat.
- No autonomous decisions — human-in-the-loop only.
- No network access, no classified data, no real defence systems.
- Demo / educational only. Not for operational military use.
"""
import json
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_FILE = HERE / "sample_data.json"
TODAY = date(2026, 12, 10)  # demo "today"; change in config for real use


def load_data(path=DATA_FILE):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def parse(d):
    y, m, dd = (int(x) for x in d.split("-"))
    return date(y, m, dd)


def check_conflicts(sessions):
    seen = {}
    conflicts = []
    for s in sessions:
        key = (s["date"], s["time"], s["location"])
        if key in seen:
            conflicts.append(
                f"CONFLICT: {s['id']} '{s['title']}' clashes with "
                f"{seen[key]} at {s['location']} on {s['date']} at {s['time']}"
            )
        else:
            seen[key] = f"{s['id']} '{s['title']}'"
    return conflicts


def check_maintenance(equipment):
    alerts = []
    for e in equipment:
        due = parse(e["next_maintenance_due"])
        if due < TODAY:
            alerts.append(
                f"OVERDUE: {e['id']} {e['name']} — maintenance was due {e['next_maintenance_due']}"
            )
        elif (due - TODAY).days <= 14:
            alerts.append(
                f"DUE SOON: {e['id']} {e['name']} — maintenance due {e['next_maintenance_due']} "
                f"({(due - TODAY).days} days)"
            )
    return alerts


def show_plan(data):
    print("=== Garland Defence Logistics AI Starter (DEMO DATA) ===")
    print(f"Demo date: {TODAY}\n")

    print(f"-- Training sessions ({len(data['training_sessions'])}) --")
    for s in sorted(data["training_sessions"], key=lambda x: (x["date"], x["time"])):
        print(f"  {s['date']} {s['time']}  {s['id']}  {s['title']} — {s['location']} ({s['attendees']} attendees)")
    print()

    conflicts = check_conflicts(data["training_sessions"])
    if conflicts:
        print("-- Scheduling conflicts --")
        for c in conflicts:
            print(f"  ! {c}")
    else:
        print("-- Scheduling conflicts: none found --")
    print()

    print(f"-- Equipment ({len(data['equipment'])}) --")
    for e in data["equipment"]:
        print(f"  {e['id']}  {e['name']} ({e['type']}) — next maintenance {e['next_maintenance_due']}, {e['status']}")
    print()
    for a in check_maintenance(data["equipment"]):
        print(f"  ! {a}")
    print()

    print(f"-- Supply deliveries ({len(data['supply_deliveries'])}) --")
    for d in sorted(data["supply_deliveries"], key=lambda x: x["delivery_date"]):
        print(f"  {d['delivery_date']}  {d['id']}  {d['item']} x{d['quantity']} -> {d['destination']} ({d['status']})")
    print()
    print("Reminder: demo data only. A human must review every plan before acting.")
    print("See SAFETY.md — no weapons, no targeting, no autonomous decisions.")


def main(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help", "help"):
        print("Usage: python3 logistics.py [--demo] [path/to/data.json]")
        print("  --demo   run on the included sample_data.json (default)")
        print("  <file>   run on your own JSON file in the same format")
        return 0
    path = DATA_FILE
    args = [a for a in argv[1:] if a != "--demo"]
    if args:
        path = Path(args[0])
    if not path.exists():
        print(f"Data file not found: {path}", file=sys.stderr)
        return 1
    show_plan(load_data(path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
