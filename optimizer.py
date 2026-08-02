"""
optimizer.py
Version 1.0.0
Complete working optimizer (Foundation)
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

    def build_calendar(self):
        current = date(self.year, self.month, 1)
        while current.month == self.month:
            self.days.append(current)
            current += timedelta(days=1)

    def build_variables(self):
        for d in range(len(self.days)):
            for doctor in self.doctors:
                self.assign[(doctor.name, d, "M")] = self.model.NewBoolVar(
                    f"{doctor.name}_{d}_M"
                )
                self.assign[(doctor.name, d, "N")] = self.model.NewBoolVar(
                    f"{doctor.name}_{d}_N"
                )

    def add_shift_constraints(self):
        for d in range(len(self.days)):
            morning = []
            night = []

            for doctor in self.doctors:
                m = self.assign[(doctor.name, d, "M")]
                n = self.assign[(doctor.name, d, "N")]

                morning.append(m)
                night.append(n)

                # No double duty
                self.model.Add(m + n <= 1)

                if d < len(self.days) - 1:
                    next_m = self.assign[(doctor.name, d + 1, "M")]
                    next_n = self.assign[(doctor.name, d + 1, "N")]

                    # No consecutive mornings
                    self.model.Add(m + next_m <= 1)

                    # No consecutive nights
                    self.model.Add(n + next_n <= 1)

                    # No night followed by next morning
                    self.model.Add(n + next_m <= 1)

            self.model.AddExactlyOne(morning)
            self.model.AddExactlyOne(night)

    def add_fixed_duties(self):
        fixed = {
            (0, "M"): "Dr Himanshu",
            (0, "N"): "Dr LC Yadav",
            (1, "M"): "Dr Garima",
            (1, "N"): "Dr Himanshu",
        }

        for (day, shift), doctor_name in fixed.items():
            key = (doctor_name, day, shift)
            if key in self.assign:
                self.model.Add(self.assign[key] == 1)

    def add_availability_constraints(self):
        for doctor in self.doctors:

            for d in range(doctor.available_from - 1):
                self.model.Add(self.assign[(doctor.name, d, "M")] == 0)
                self.model.Add(self.assign[(doctor.name, d, "N")] == 0)

            for leave_day in doctor.unavailable:
                idx = leave_day - 1
                if 0 <= idx < len(self.days):
                    self.model.Add(self.assign[(doctor.name, idx, "M")] == 0)
                    self.model.Add(self.assign[(doctor.name, idx, "N")] == 0)

            if doctor.morning_only:
                for d in range(len(self.days)):
                    self.model.Add(self.assign[(doctor.name, d, "N")] == 0)

    def solve(self):
        status = self.solver.Solve(self.model)
        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            raise Exception("No feasible roster found.")

    def extract_solution(self):
        self.solution = []

        for d, day in enumerate(self.days):
            morning = ""
            night = ""

            for doctor in self.doctors:
                if self.solver.Value(self.assign[(doctor.name, d, "M")]):
                    morning = doctor.name
                if self.solver.Value(self.assign[(doctor.name, d, "N")]):
                    night = doctor.name

            self.solution.append({
                "date": day,
                "morning": morning,
                "night": night
            })

    def generate(self):
        self.build_calendar()
        self.build_variables()
        self.add_shift_constraints()
        self.add_fixed_duties()
        self.add_availability_constraints()
        self.solve()
        self.extract_solution()
        return self.solution