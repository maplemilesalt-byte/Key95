#!/usr/bin/env python3
"""Generate and validate strings in the DDDYY-OEM-00NNNNN-ZZZZZ format.

The date prefix is selected from January 1, 1995 through December 31, 2003.
The seven-digit OEM segment always begins with ``00`` and has a digit sum
that is divisible by 7.
"""

from __future__ import annotations

import argparse
import random
import re
from datetime import date, timedelta
from typing import Optional

START_DATE = date(1995, 1, 1)
END_DATE = date(2003, 12, 31)
CODE_RE = re.compile(r"^(?P<day>\d{3})(?P<year>\d{2})-OEM-(?P<oem>\d{7})-(?P<tail>\d{5})$")


def _random_date(rng: random.Random) -> date:
    """Return a random date within the supported inclusive range."""
    span = (END_DATE - START_DATE).days
    return START_DATE + timedelta(days=rng.randint(0, span))


def _date_prefix(selected_date: date) -> str:
    """Return the DDDYY prefix for a supported date."""
    if not START_DATE <= selected_date <= END_DATE:
        raise ValueError("date must be between 1995-01-01 and 2003-12-31")
    return f"{selected_date.timetuple().tm_yday:03d}{selected_date.year % 100:02d}"


def _oem_segment(rng: random.Random) -> str:
    """Return a seven-digit segment starting with 00 and divisible by 7 by digit sum."""
    digits = [rng.randint(0, 9) for _ in range(4)]
    checksum = (-sum(digits)) % 7
    digits.append(checksum)
    return "00" + "".join(str(digit) for digit in digits)


def generate_code(*, rng: Optional[random.Random] = None, selected_date: Optional[date] = None) -> str:
    """Generate one formatted code.

    Args:
        rng: Optional random number generator, useful for deterministic tests.
        selected_date: Optional explicit date for the DDDYY prefix.
    """
    rng = rng or random.SystemRandom()
    selected_date = selected_date or _random_date(rng)
    tail = "".join(str(rng.randint(0, 9)) for _ in range(5))
    return f"{_date_prefix(selected_date)}-OEM-{_oem_segment(rng)}-{tail}"


def validate_code(code: str) -> bool:
    """Return True if a code satisfies the requested format and constraints."""
    match = CODE_RE.fullmatch(code)
    if not match:
        return False

    day_of_year = int(match.group("day"))
    year = int(match.group("year"))
    full_year = 1900 + year if year >= 95 else 2000 + year
    if not 1995 <= full_year <= 2003:
        return False

    try:
        selected_date = date(full_year, 1, 1) + timedelta(days=day_of_year - 1)
    except ValueError:
        return False
    if selected_date.year != full_year or not START_DATE <= selected_date <= END_DATE:
        return False

    oem = match.group("oem")
    return oem.startswith("00") and sum(int(digit) for digit in oem) % 7 == 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate DDDYY-OEM-00NNNNN-ZZZZZ strings.")
    parser.add_argument("count", nargs="?", type=int, default=1, help="number of strings to generate")
    args = parser.parse_args()

    if args.count < 1:
        parser.error("count must be at least 1")

    for _ in range(args.count):
        print(generate_code())


if __name__ == "__main__":
    main()
