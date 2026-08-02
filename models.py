"""
models.py
Data models for Hospital Duty Roster Optimizer
Version 0.2
"""

from dataclasses import dataclass, field
from datetime import date
from typing import List, Optional


@dataclass
class Doctor:
    name: str
    morning_only: bool = False
    night_only: bool = False
    available_from: int = 1
    unavailable: List[int] = field(default_factory=list)

    # Statistics
    morning_count: int = 0
    night_count: int = 0
    holiday_count: int = 0
    sunday_count: int = 0
    total_duties: int = 0


@dataclass
class Assignment:
    doctor: Optional[Doctor] = None


@dataclass
class DayRoster:
    duty_date: date
    morning: Assignment = field(default_factory=Assignment)
    night: Assignment = field(default_factory=Assignment)


@dataclass
class MonthRoster:
    year: int
    month: int
    days: List[DayRoster] = field(default_factory=list)