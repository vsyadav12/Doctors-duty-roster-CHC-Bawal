"""
models.py
Hospital Duty Roster Optimizer
Version 2.0
"""

from dataclasses import dataclass, field
from datetime import date
from typing import List, Optional


@dataclass
class Doctor:

    # Identity
    name: str

    # Duty Rules
    morning_only: bool = False
    night_only: bool = False

    available_from: int = 1

    unavailable: List[int] = field(default_factory=list)

    # Fairness
    fairness_group: str = "core"

    gender: str = "male"

    priority: int = 1

    # Scheduling Rules

    max_consecutive_mornings: int = 99

    max_consecutive_nights: int = 1

    can_work_holidays: bool = True

    can_work_sundays: bool = True

    # Live Statistics

    morning_count: int = 0

    night_count: int = 0

    sunday_morning: int = 0

    sunday_night: int = 0

    holiday_morning: int = 0

    holiday_night: int = 0

    total_duties: int = 0

    available_days: int = 0

    duty_ratio: float = 0.0

    penalty: int = 0


# ---------------------------------------------------------


@dataclass
class Assignment:

    doctor: Optional[Doctor] = None


# ---------------------------------------------------------


@dataclass
class DayRoster:

    duty_date: date

    morning: Assignment = field(default_factory=Assignment)

    night: Assignment = field(default_factory=Assignment)


# ---------------------------------------------------------


@dataclass
class MonthRoster:

    year: int

    month: int

    days: List[DayRoster] = field(default_factory=list)