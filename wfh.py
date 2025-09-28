#!/usr/bin/env python3
"""
WFH Diary CSV Generator

Generates a CSV file with the following columns for each working day (Mon-Fri)
within a given date range, excluding Australian public holidays for a specified state:

- Date
- Start Time (default: 8:30 AM)
- End Time (default: 5:00 PM)
- Personal Time (default: 1)
- Total Hours (default: 7.5)
- Description (default: "coding and development, meeting")

Defaults are set to generate entries for July 2025 in NSW.

Usage examples:
  python wfh.py
  python wfh.py --start 2025-07-01 --end 2025-07-31 --state NSW --out wfh_july_2025.csv

Requires: `holidays` package
  pip install holidays
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from datetime import date, datetime, timedelta
import os
from typing import Iterable, List, Optional

try:
    import holidays  # type: ignore
except ImportError as e:
    raise SystemExit(
        "The 'holidays' package is required. Install it with:\n\n  pip install holidays\n"
    ) from e


# Supported Australian state/territory codes per `holidays` package
AU_STATE_CODES = {
    "ACT",
    "NSW",
    "NT",
    "QLD",
    "SA",
    "TAS",
    "VIC",
    "WA",
}


@dataclass
class DiaryRow:
    date: date
    start_time: str = "8:30 AM"
    end_time: str = "5:00 PM"
    personal_time: float = 1.0
    total_hours: float = 7.5
    description: str = "coding and development, meeting"

    def to_csv_row(self) -> List[str]:
        return [
            self.date.isoformat(),
            self.start_time,
            self.end_time,
            f"{self.personal_time:g}",
            f"{self.total_hours:g}",
            self.description,
        ]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a WFH diary CSV for weekdays excluding AU public holidays.")
    parser.add_argument(
        "--start",
        type=str,
        default="2025-07-01",
        help="Start date inclusive in YYYY-MM-DD (default: 2025-07-01)",
    )
    parser.add_argument(
        "--end",
        type=str,
        default="2025-07-31",
        help="End date inclusive in YYYY-MM-DD (default: 2025-07-31)",
    )
    parser.add_argument(
        "--state",
        type=str,
        default="NSW",
        help="Australian state/territory code (ACT, NSW, NT, QLD, SA, TAS, VIC, WA). Default: NSW",
    )
    parser.add_argument(
        "--out",
        type=str,
        default=None,
        help="Output CSV file path. Default: wfh_<YYYY-MM>.csv in current directory",
    )
    parser.add_argument(
        "--desc",
        type=str,
        default="coding and development, meeting",
        help="Override description text (default: 'coding and development, meeting')",
    )
    parser.add_argument(
        "--start-time",
        type=str,
        default="8:30 AM",
        help="Override start time text (default: '8:30 AM')",
    )
    parser.add_argument(
        "--end-time",
        type=str,
        default="5:00 PM",
        help="Override end time text (default: '5:00 PM')",
    )
    parser.add_argument(
        "--personal-time",
        type=float,
        default=1.0,
        help="Override personal time hours (default: 1)",
    )
    parser.add_argument(
        "--total-hours",
        type=float,
        default=7.5,
        help="Override total hours (default: 7.5)",
    )
    return parser.parse_args()


def daterange(start: date, end: date) -> Iterable[date]:
    cur = start
    one_day = timedelta(days=1)
    while cur <= end:
        yield cur
        cur += one_day


def validate_state(state: str) -> str:
    s = state.strip().upper()
    if s not in AU_STATE_CODES:
        raise SystemExit(
            f"Unsupported state '{state}'. Choose one of: {', '.join(sorted(AU_STATE_CODES))}"
        )
    return s


def get_holidays_au(state: str, years: Iterable[int]) -> holidays.HolidayBase:
    state_code = validate_state(state)
    return holidays.Australia(state=state_code, years=list(set(years)))


def generate_rows(
    start: date,
    end: date,
    state: str,
    start_time: str,
    end_time: str,
    personal_time: float,
    total_hours: float,
    description: str,
) -> List[DiaryRow]:
    years = {start.year, end.year}
    au_holidays = get_holidays_au(state, years)

    rows: List[DiaryRow] = []
    for d in daterange(start, end):
        # Monday=0 ... Sunday=6
        if d.weekday() >= 5:
            continue  # skip weekends
        if d in au_holidays:
            continue  # skip public holidays
        rows.append(
            DiaryRow(
                date=d,
                start_time=start_time,
                end_time=end_time,
                personal_time=personal_time,
                total_hours=total_hours,
                description=description,
            )
        )
    return rows


def default_output_path(start: date) -> str:
    return os.path.abspath(f"wfh_{start.strftime('%Y-%m')}.csv")


def write_csv(rows: List[DiaryRow], out_path: str) -> None:
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Start Time", "End Time", "Personal Time", "Total Hours", "Description"])
        for r in rows:
            writer.writerow(r.to_csv_row())


def main() -> None:
    args = parse_args()

    try:
        start_dt = datetime.strptime(args.start, "%Y-%m-%d").date()
        end_dt = datetime.strptime(args.end, "%Y-%m-%d").date()
    except ValueError as e:
        raise SystemExit("Dates must be in YYYY-MM-DD format") from e

    if end_dt < start_dt:
        raise SystemExit("End date must be on or after start date")

    out_path = args.out or default_output_path(start_dt)

    rows = generate_rows(
        start=start_dt,
        end=end_dt,
        state=args.state,
        start_time=args.start_time,
        end_time=args.end_time,
        personal_time=args.personal_time,
        total_hours=args.total_hours,
        description=args.desc,
    )

    write_csv(rows, out_path)
    print(f"Generated {len(rows)} rows -> {out_path}")


if __name__ == "__main__":
    main()

