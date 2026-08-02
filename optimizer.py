"""
Hospital Duty Roster Optimizer
Version 1.0
Part 5
"""

from datetime import date, timedelta
from ortools.sat.python import cp_model


class Optimizer:

    def __init__(self, doctors):

        self.doctors = doctors
        self.year = 2026
        self.month = 8

        self.model = cp_model.CpModel()
        self.solver = cp_model.CpSolver()

        self.days = []
        self.assign = {}
        self.solution = []

    # --------------------------------------------------

    def build_calendar(self):

        current = date(self.year, self.month, 1)

        while current.month == self.month:

            self.days.append(current)
            current += timedelta(days=1)

    # --------------------------------------------------

    def build_variables(self):

        for d in range(len(self.days)):

            for doctor in self.doctors:

                self.assign[(doctor.name, d, "M")] = self.model.NewBoolVar(
                    f"{doctor.name}_{d}_M"
                )

                self.assign[(doctor.name, d, "N")] = self.model.NewBoolVar(
                    f"{doctor.name}_{d}_N"
                )

    # --------------------------------------------------

    def add_shift_constraints(self):

        for d in range(len(self.days)):

            morning = []
            night = []

            for doctor in self.doctors:

                m = self.assign[(doctor.name, d, "M")]
                n = self.assign[(doctor.name, d, "N")]

                morning.append(m)
                night.append(n)

                # Cannot do both shifts
                self.model.Add(m + n <= 1)

            self.model.AddExactlyOne(morning)
            self.model.AddExactlyOne(night)

    # --------------------------------------------------

    def add_fixed_duties(self):

        fixed = {

            (0, "M"): "Dr Himanshu",
            (0, "N"): "Dr LC Yadav",

            (1, "M"): "Dr Garima",
            (1, "N"): "Dr Himanshu"

        }

        for (day, shift), doctor_name in fixed.items():

            if (doctor_name, day, shift) in self.assign:

                self.model.Add(
                    self.assign[(doctor_name, day, shift)] == 1
                )

    # --------------------------------------------------

    def add_availability_constraints(self):

        for doctor in self.doctors:

            # Before joining
            for d in range(doctor.available_from - 1):

                self.model.Add(
                    self.assign[(doctor.name, d, "M")] == 0
                )

                self.model.Add(
                    self.assign[(doctor.name, d, "N")] == 0
                )

            # Leave / unavailable dates
            for leave_day in doctor.unavailable:

                day_index = leave_day - 1

                if 0 <= day_index < len(self.days):

                    self.model.Add(
                        self.assign[(doctor.name, day_index, "M")] == 0
                    )

                    self.model.Add(
                        self.assign[(doctor.name, day_index, "N")] == 0
                    )

            # Morning only
            if doctor.morning_only:

                for d in range(len(self.days)):

                    self.model.Add(
                        self.assign[(doctor.name, d, "N")] == 0
                    )

    # --------------------------------------------------

    def solve(self):

        status = self.solver.Solve(self.model)

        if status not in (
            cp_model.OPTIMAL,
            cp_model.FEASIBLE
        ):
            raise Exception("No feasible roster found.")

    # --------------------------------------------------

    def extract_solution(self):

        self.solution = []

        for d, day in enumerate(self.days):

            morning = ""
            night = ""

            for doctor in self.doctors:

                if self.solver.Value(
                    self.assign[(doctor.name, d, "M")]
                ):
                    morning = doctor.name

                if self.solver.Value(
                    self.assign[(doctor.name, d, "N")]
                ):
                    night = doctor.name

            self.solution.append({

                "date": day,
                "morning": morning,
                "night": night

            })

    # --------------------------------------------------

    def generate(self):

        self.build_calendar()

        self.build_variables()

        self.add_shift_constraints()

        self.add_fixed_duties()

        self.add_availability_constraints()

        self.solve()

        self.extract_solution()

        return self.solution