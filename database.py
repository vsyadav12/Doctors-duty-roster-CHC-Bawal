"""
database.py
Hospital Duty Roster Optimizer
Version 2.0
"""

import json
import os

from models import Doctor


class Database:

    @staticmethod
    def load_doctors():

        path = os.path.join("data", "doctors.json")

        with open(path, "r", encoding="utf-8") as file:

            raw = json.load(file)

        doctors = []

        for d in raw["doctors"]:

            doctors.append(

                Doctor(

                    # Identity
                    name=d["name"],

                    # Duty Rules
                    morning_only=d.get("morning_only", False),
                    night_only=d.get("night_only", False),

                    available_from=d.get("available_from", 1),
                    unavailable=d.get("unavailable", []),

                    # Fairness
                    fairness_group=d.get("fairness_group", "core"),
                    gender=d.get("gender", "male"),
                    priority=d.get("priority", 1),

                    # Scheduling Rules
                    max_consecutive_mornings=d.get(
                        "max_consecutive_mornings",
                        99
                    ),

                    max_consecutive_nights=d.get(
                        "max_consecutive_nights",
                        1
                    ),

                    can_work_holidays=d.get(
                        "can_work_holidays",
                        True
                    ),

                    can_work_sundays=d.get(
                        "can_work_sundays",
                        True
                    )

                )

            )

        return doctors