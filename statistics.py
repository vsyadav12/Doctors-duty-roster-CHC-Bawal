from collections import defaultdict
from datetime import date


class Statistics:

    def __init__(self, doctors, holidays=None):

        self.doctors = doctors
        self.holidays = set(holidays or [])

    def calculate(self, roster):

        stats = {}

        for doctor in self.doctors:

            stats[doctor.name] = {
                "doctor": doctor.name,
                "morning": 0,
                "night": 0,
                "total": 0,
                "sunday_morning": 0,
                "sunday_night": 0,
                "holiday_morning": 0,
                "holiday_night": 0,
                "available_days": 0,
                "duty_ratio": 0.0
            }

            for day in range(doctor.available_from, 32):

                if day not in doctor.unavailable:
                    stats[doctor.name]["available_days"] += 1

        for duty in roster:

            duty_date = duty["date"]

            morning = duty["morning"]
            night = duty["night"]

            if morning:

                stats[morning]["morning"] += 1
                stats[morning]["total"] += 1

                if duty_date.weekday() == 6:
                    stats[morning]["sunday_morning"] += 1

                if duty_date.isoformat() in self.holidays:
                    stats[morning]["holiday_morning"] += 1

            if night:

                stats[night]["night"] += 1
                stats[night]["total"] += 1

                if duty_date.weekday() == 6:
                    stats[night]["sunday_night"] += 1

                if duty_date.isoformat() in self.holidays:
                    stats[night]["holiday_night"] += 1

        for doctor in self.doctors:

            available = stats[doctor.name]["available_days"]

            if available > 0:

                stats[doctor.name]["duty_ratio"] = round(
                    stats[doctor.name]["total"] / available,
                    3
                )

        return stats

    def print_summary(self, stats):

        print("\n==============================")
        print(" DUTY STATISTICS")
        print("==============================")

        for doctor in stats.values():

            print(
                f"{doctor['doctor']:18}"
                f" Total:{doctor['total']:2}"
                f" M:{doctor['morning']:2}"
                f" N:{doctor['night']:2}"
                f" Sun:{doctor['sunday_morning']+doctor['sunday_night']:2}"
                f" Hol:{doctor['holiday_morning']+doctor['holiday_night']:2}"
                f" Ratio:{doctor['duty_ratio']:.3f}"
            )

        print("==============================")