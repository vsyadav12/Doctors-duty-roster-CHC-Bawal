import json
import os

from models import Doctor


class Database:

    @staticmethod
    def load_doctors():

        path = os.path.join("data", "doctors.json")

        with open(path, "r", encoding="utf-8") as f:

            raw = json.load(f)

        doctors = []

        for d in raw["doctors"]:

            doctors.append(

                Doctor(

                    name=d["name"],

                    morning_only=d["morning_only"],

                    night_only=d["night_only"],

                    available_from=d["available_from"],

                    unavailable=d["unavailable"]

                )

            )

        return doctors