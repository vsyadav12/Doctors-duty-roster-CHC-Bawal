"""
Hospital Duty Roster Optimizer
Version 1.0
Part 1
"""

from datetime import date, timedelta

from ortools.sat.python import cp_model


class Optimizer:

    def __init__(self, doctors):

        self.doctors = doctors

        self.year = 2026
        self.month = 8

        self.model = cp_model.CpModel()

        self.days = []

        self.assign = {}

        self.solution = []

    def build_calendar(self):

        current = date(self.year, self.month, 1)

        while current.month == self.month:

            self.days.append(current)

            current += timedelta(days=1)

    def build_variables(self):

        shifts = ["M", "N"]

        for d in range(len(self.days)):

            for doctor in self.doctors:

                for shift in shifts:

                    self.assign[(doctor.name, d, shift)] = self.model.NewBoolVar(

                        f"{doctor.name}_{d}_{shift}"

                    )

    def generate(self):

        self.build_calendar()

        self.build_variables()

        return self.assign