import customtkinter as ctk
from tkinter import messagebox

from database import Database

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class App:

    def __init__(self):

        self.root = ctk.CTk()

        self.root.geometry("950x700")

        self.root.title("Hospital Duty Roster Optimizer")

        self.root.resizable(False, False)

        self.doctors = Database.load_doctors()

        title = ctk.CTkLabel(

            self.root,

            text="Hospital Duty Roster Optimizer",

            font=("Arial", 28, "bold")

        )

        title.pack(pady=20)

        frame = ctk.CTkFrame(self.root)

        frame.pack(fill="x", padx=20)

        ctk.CTkLabel(

            frame,

            text="Doctors",

            font=("Arial", 20, "bold")

        ).pack(pady=10)

        for doctor in self.doctors:

            ctk.CTkLabel(

                frame,

                text=doctor.name,

                anchor="w"

            ).pack(anchor="w", padx=20)

        ctk.CTkButton(

            self.root,

            text="Generate",

            width=220,

            height=45,

            command=self.generate

        ).pack(pady=25)

        self.status = ctk.CTkLabel(

            self.root,

            text="Ready",

            font=("Arial", 15)

        )

        self.status.pack()

        self.root.mainloop()

    def generate(self):

        self.status.configure(

            text=f"{len(self.doctors)} doctors loaded successfully."

        )

        messagebox.showinfo(

            "Success",

            f"{len(self.doctors)} doctors loaded.\n\nOptimizer will be connected next."

        )


if __name__ == "__main__":

    App()