from dataclasses import dataclass, field
from typing import List


@dataclass
class Doctor:

    name: str

    morning_only: bool = False

    night_only: bool = False

    available_from: int = 1

    unavailable: List[int] = field(default_factory=list)

    preferred_morning: bool = False

    preferred_night: bool = False

    fixed_morning: List[int] = field(default_factory=list)

    fixed_night: List[int] = field(default_factory=list)


@dataclass
class Duty:

    day: int

    morning: str | None = None

    night: str | None = None