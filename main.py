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

        # Load doctors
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
        # Doctors Frame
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
            width=220,
            height=45,
            command=self.generate
        )

        generate_button.pack(pady=25)

        # ==========================
        # Status Label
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

            roster = optimizer.generate()

            self.status.configure(
                text=f"Status : {len(roster)} days generated"
            )

            preview = ""

            for row in roster[:5]:

                preview += (
                    f"{row['date'].strftime('%d-%b-%Y')}\n"
                    f"Morning : {row['morning']}\n"
                    f"Night : {row['night']}\n\n"
                )

            messagebox.showinfo(
                "Roster Generated",
                preview
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e))


if __name__ == "__main__":
    App()