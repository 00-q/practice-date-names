"""The command: `date-names 2026-05-01 --language de`."""

import argparse
from datetime import date
from typing import List, Optional

from date_names.dates import long_date, week_number, week_start
from date_names.names import languages


def main(args: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="date-names", description="Writes a date out, with its week.")
    parser.add_argument("day", type=date.fromisoformat, help="the date, such as 2026-05-01")
    parser.add_argument("--language", choices=languages(), default="en", help="the language of the names")
    parser.add_argument("--first", choices=["monday", "sunday"], default="monday", help="the day a week starts on")
    asked = parser.parse_args(args)
    print(long_date(asked.day, asked.language))
    print(f"{week_number(asked.day)}, from {long_date(week_start(asked.day, asked.first), asked.language)}")
    return 0
