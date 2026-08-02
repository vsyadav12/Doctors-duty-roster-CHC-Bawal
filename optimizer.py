"""
Hospital Duty Roster Optimizer
Version 0.2
"""

from datetime import date, timedelta


class Optimizer:

    def __init__(self, doctors):

        self.doctors = doctors

        self.year = 2026

        self.month = 8

        self.days = []

        self.roster = []

    def build_calendar(self):

        current = date(self.year, self.month, 1)

        while current.month == self.month:

            self.days.append(current)

            current += timedelta(days=1)

    def create_empty_roster(self):

        self.roster = []

        for day in self.days:

            self.roster.append({

                "date": day,

                "morning": None,

                "night": None

            })

    def generate(self):

        self.build_calendar()

        self.create_empty_roster()

        return self.roster