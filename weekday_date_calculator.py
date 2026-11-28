"""Calculate weekdays and move across Monday-Friday business days."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, timedelta


def parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError("date must be a valid YYYY-MM-DD calendar date") from exc


def add_business_days(start: date, count: int) -> date:
    """Move count weekdays, excluding the start date; weekends are skipped."""
    current = start
    direction = 1 if count >= 0 else -1
    remaining = abs(count)
    while remaining:
        current += timedelta(days=direction)
        if current.weekday() < 5:
            remaining -= 1
    return current


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Inspect a date or move by Monday-Friday business days.")
    parser.add_argument("date", help="date in YYYY-MM-DD format")
    parser.add_argument("--business-days", type=int, help="signed number of weekdays to move")
    args = parser.parse_args(argv)
    try:
        start = parse_date(args.date)
        result = add_business_days(start, args.business_days) if args.business_days is not None else start
    except (ValueError, OverflowError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 2
    print(json.dumps({"ok": True, "date": result.isoformat(), "weekday": result.strftime("%A"),
                      "is_weekday": result.weekday() < 5,
                      "business_days_moved": args.business_days}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
