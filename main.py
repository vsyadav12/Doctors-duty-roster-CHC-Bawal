import customtkinter as ctk
from tkinter import messagebox

from database import Database
from optimizer import Optimizer

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class App:

    def __init__(self):

        self.root = ctk.CTk()

        self.root.title("Hospital Duty Roster Optimizer")
        self.root.geometry("950x700")
        self.root.resizable(False, False)

        self.doctors = Database.load_doctors()

        # ==========================
        # Title
        # ==========================

        title = ctk.CTkLabel(
            self.root,
            text="Hospital Duty Roster Optimizer",
            font=("Arial", 28, "bold")
        )

        title.pack(pady=20)

        subtitle = ctk.CTkLabel(
            self.root,
            text="CHC Bawal Emergency Duty Roster",
            font=("Arial", 16)
        )

        subtitle.pack(pady=(0, 20))

        # ==========================
        # Doctors
        # ==========================

        doctor_frame = ctk.CTkFrame(self.root)

        doctor_frame.pack(fill="x", padx=20)

        heading = ctk.CTkLabel(
            doctor_frame,
            text="Doctors",
            font=("Arial", 20, "bold")
        )

        heading.pack(pady=10)

        for doctor in self.doctors:

            label = ctk.CTkLabel(
                doctor_frame,
                text=doctor.name,
                anchor="w",
                font=("Arial", 15)
            )

            label.pack(anchor="w", padx=20)

        # ==========================
        # Generate Button
        # ==========================

        generate_button = ctk.CTkButton(
            self.root,
            text="Generate Roster",
            width=240,
            height=45,
            command=self.generate
        )

        generate_button.pack(pady=30)

        # ==========================
        # Status
        # ==========================

        self.status = ctk.CTkLabel(
            self.root,
            text="Status : Ready",
            font=("Arial", 15)
        )

        self.status.pack(pady=10)

        self.root.mainloop()

    def generate(self):

        try:

            optimizer = Optimizer(self.doctors)

            variables = optimizer.generate()

            total_variables = len(variables)

            self.status.configure(
                text=f"Status : Optimizer Ready ({total_variables} variables)"
            )

            messagebox.showinfo(
                "Optimizer",
                f"CP-SAT model created successfully.\n\n"
                f"Doctors : {len(self.doctors)}\n"
                f"Days : 31\n"
                f"Decision Variables : {total_variables}"
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


if __name__ == "__main__":
    App()