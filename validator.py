"""
validator.py
CHC Bawal Duty Roster Optimizer
Release 2.0.1
"""

from datetime import date


class Validator:

    def __init__(self, doctors):

        self.doctors = doctors

        self.doctor_map = {}

        for doctor in doctors:

            self.doctor_map[doctor.name] = doctor

    # ---------------------------------------------------------

    def validate(self, roster):

        errors = []

        errors.extend(self.check_daily_coverage(roster))
        errors.extend(self.check_double_duty(roster))
        errors.extend(self.check_availability(roster))
        errors.extend(self.check_morning_only(roster))
        errors.extend(self.check_night_to_morning(roster))
        errors.extend(self.check_lc_ramniwas(roster))

        return errors

    # ---------------------------------------------------------

    def check_daily_coverage(self, roster):

        errors = []

        for day in roster:

            if not day["morning"]:
                errors.append(
                    f"{day['date']} : Morning duty missing"
                )

            if not day["night"]:
                errors.append(
                    f"{day['date']} : Night duty missing"
                )

        return errors

    # ---------------------------------------------------------

    def check_double_duty(self, roster):

        errors = []

        for day in roster:

            if day["morning"] == day["night"]:

                errors.append(
                    f"{day['date']} : {day['morning']} has both shifts"
                )

        return errors

    # ---------------------------------------------------------

    def check_availability(self, roster):

        errors = []

        for duty in roster:

            duty_day = duty["date"].day

            for shift in ["morning", "night"]:

                doctor_name = duty[shift]

                if doctor_name == "":
                    continue

                doctor = self.doctor_map[doctor_name]

                if duty_day < doctor.available_from:

                    errors.append(
                        f"{doctor_name} assigned before available date ({duty['date']})"
                    )

                if duty_day in doctor.unavailable:

                    errors.append(
                        f"{doctor_name} assigned on unavailable day ({duty['date']})"
                    )

        return errors

    # ---------------------------------------------------------

    def check_morning_only(self, roster):

        errors = []

        for duty in roster:

            doctor_name = duty["night"]

            if doctor_name == "":
                continue

            doctor = self.doctor_map[doctor_name]

            if doctor.morning_only:

                errors.append(
                    f"{doctor_name} given night duty on {duty['date']}"
                )

        return errors

    # ---------------------------------------------------------

    def check_night_to_morning(self, roster):

        errors = []

        for i in range(len(roster) - 1):

            night_doctor = roster[i]["night"]

            next_morning = roster[i + 1]["morning"]

            if night_doctor == next_morning:

                errors.append(

                    f"{night_doctor} : Night "
                    f"{roster[i]['date']} -> Morning "
                    f"{roster[i+1]['date']}"

                )

        return errors

    # ---------------------------------------------------------

    def check_lc_ramniwas(self, roster):

        errors = []

        for i in range(len(roster) - 1):

            night1 = roster[i]["night"]
            night2 = roster[i + 1]["night"]

            if (

                night1 == "Dr LC Yadav"
                and
                night2 == "Dr Ramniwas"

            ):

                errors.append(

                    f"LC → Ramniwas consecutive nights "
                    f"({roster[i]['date']} -> {roster[i+1]['date']})"

                )

            if (

                night1 == "Dr Ramniwas"
                and
                night2 == "Dr LC Yadav"

            ):

                errors.append(

                    f"Ramniwas → LC consecutive nights "
                    f"({roster[i]['date']} -> {roster[i+1]['date']})"

                )

        return errors

    # ---------------------------------------------------------

    def print_report(self, errors):

        print()

        print("=" * 60)

        print("VALIDATION REPORT")

        print("=" * 60)

        if len(errors) == 0:

            print("✓ Roster Passed All Validation Checks")

        else:

            print(f"{len(errors)} validation error(s)\n")

            for error in errors:

                print("•", error)

        print("=" * 60)