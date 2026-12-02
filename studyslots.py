"""Plan fixed 25-minute study sessions before inclusive deadlines."""
import argparse
from datetime import date, timedelta
import json
from pathlib import Path
import sys

SESSION = 25


def count(value, name, minimum, maximum):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(f"{name} must be an integer from {minimum} to {maximum}")
    return value


def make_plan(data):
    start = date.fromisoformat(data["start"])
    capacities = data["daily_minutes"]
    if len(capacities) != 7:
        raise ValueError("daily_minutes requires seven values, Monday through Sunday")
    capacities = [count(n, "daily minutes", 0, 1440) // SESSION for n in capacities]
    tasks = []
    for task in data["tasks"]:
        name = task["name"].strip()
        if not name or not name.isprintable():
            raise ValueError("task names must be nonblank and printable")
        due = date.fromisoformat(task["due"])
        minutes = count(task["minutes"], "study minutes", SESSION, 10000)
        if minutes % SESSION:
            raise ValueError("task minutes must be a multiple of 25")
        if (due - start).days > 366:
            raise ValueError("deadline must be within 366 days of start")
        tasks.append((due, name, minutes // SESSION))

    day = start
    used = 0
    schedule = {}
    gaps = []
    for due, name, remaining in sorted(tasks, key=lambda task: task[0]):
        while remaining and day <= due:
            available = capacities[day.weekday()] - used
            if available == 0:
                day += timedelta(days=1)
                used = 0
                continue
            assigned = min(remaining, available)
            schedule.setdefault(day, []).append((name, assigned))
            used += assigned
            remaining -= assigned
        if remaining:
            gaps.append((due, name, remaining))
    return schedule, gaps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        schedule, gaps = make_plan(data)
    except (OSError, KeyError, TypeError, AttributeError, ValueError, OverflowError) as error:
        parser.exit(2, f"Input error: {error}\n")
    print("STUDYSLOTS  |  25 minutes per session")
    print()
    for day, items in schedule.items():
        print(f"{day:%a %d %b}")
        for name, sessions in items:
            print(f"  {sessions} x 25 min   {name}")
    print()
    print("DEADLINE GAPS")
    if not gaps:
        print("  All tasks fit by their deadlines.")
    for due, name, missing in gaps:
        print(f"  {name}: {missing * SESSION} min short by {due:%a %d %b}")
    return 1 if gaps else 0


if __name__ == "__main__":
    sys.exit(main())

