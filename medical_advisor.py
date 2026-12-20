"""Tkinter user interface for the Medical Advisor university project."""

import tkinter as tk
from tkinter import messagebox, ttk

from medical_data import MedicalAdvisorService


class MedicalAdvisorApp:
    """Controls the GUI and delegates data operations to the service class."""

    BACKGROUND = "#f0f0f0"
    BLUE = "#2196F3"
    GREY = "#757575"

    def __init__(self, root, service=None):
        self.root = root
        self.service = service or MedicalAdvisorService()
        self.current_frame = None
        self.current_scenario = None
        self.symptom_vars = {}

        self.root.title("Medical Advisor - University OOP Project")
        self.root.geometry("800x650")
        self.root.minsize(600, 500)
        self.root.configure(bg=self.BACKGROUND)
        self.show_main_screen()

    def _new_screen(self):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = tk.Frame(self.root, bg=self.BACKGROUND)
        self.current_frame.pack(fill="both", expand=True, padx=24, pady=20)
        return self.current_frame

    def _heading(self, parent, text, size=20):
        tk.Label(
            parent, text=text, font=("Helvetica", size, "bold"),
            bg=self.BACKGROUND, wraplength=700
        ).pack(pady=16)

    def _button(self, parent, text, command, color=BLUE):
        tk.Button(
            parent, text=text, command=command, font=("Helvetica", 12),
            bg=color, fg="white", activeforeground="white",
            padx=14, pady=8, cursor="hand2"
        ).pack(pady=7)

    def show_main_screen(self):
        frame = self._new_screen()
        self._heading(frame, "Welcome to Medical Advisor", 24)
        tk.Label(
            frame,
            text="A university project demonstrating Python OOP and basic data structures.",
            font=("Helvetica", 11), bg=self.BACKGROUND, wraplength=600
        ).pack(pady=8)
        self._button(frame, "I'm Feeling Well - Get Health Tips", self.show_wellness_tips, "#4CAF50")
        self._button(frame, "I'm Not Feeling Well", self.show_scenario_selection, "#FF5722")
        self._button(frame, "Exit", self.root.destroy, self.GREY)

    def show_wellness_tips(self):
        frame = self._new_screen()
        self._heading(frame, "Daily Wellness Tips")
        for tip in self.service.get_wellness_tips():
            tk.Label(
                frame, text=f"• {tip}", font=("Helvetica", 12),
                bg=self.BACKGROUND, wraplength=650, justify="left"
            ).pack(anchor="w", pady=5)
        self._button(frame, "Back to Main Menu", self.show_main_screen, self.GREY)

    def show_scenario_selection(self):
        frame = self._new_screen()
        self._heading(frame, "Choose a Situation")
        emergency_frame = tk.LabelFrame(
            frame, text="Emergency Warning Signs", font=("Helvetica", 12, "bold"),
            bg=self.BACKGROUND, fg="red", padx=10, pady=8
        )
        emergency_frame.pack(fill="x", pady=8)

        for scenario in self.service.get_emergency_scenarios():
            tk.Button(
                emergency_frame, text=scenario,
                command=lambda selected=scenario: self.show_emergency_screen(selected),
                font=("Helvetica", 11), bg="#D32F2F", fg="white"
            ).pack(fill="x", pady=3)

        normal_frame = tk.LabelFrame(
            frame, text="General Symptom Categories",
            font=("Helvetica", 12, "bold"), bg=self.BACKGROUND, padx=10, pady=8
        )
        normal_frame.pack(fill="x", pady=8)
        for scenario in self.service.get_scenario_names():
            tk.Button(
                normal_frame, text=scenario,
                command=lambda selected=scenario: self.show_symptoms(selected),
                font=("Helvetica", 11), bg=self.BLUE, fg="white"
            ).pack(fill="x", pady=3)
        self._button(frame, "Back to Main Menu", self.show_main_screen, self.GREY)

    def show_symptoms(self, scenario):
        self.current_scenario = scenario
        self.symptom_vars = {}
        frame = self._new_screen()
        self._heading(frame, f"Select Symptoms: {scenario}")
        for symptom in self.service.get_symptoms(scenario):
            variable = tk.BooleanVar(value=False)
            self.symptom_vars[symptom] = variable
            tk.Checkbutton(
                frame, text=symptom, variable=variable,
                font=("Helvetica", 12), bg=self.BACKGROUND
            ).pack(anchor="w", pady=4)
        self._button(frame, "Next", self.show_severity_scale)
        self._button(frame, "Back", self.show_scenario_selection, self.GREY)

    def show_severity_scale(self):
        selected = [name for name, variable in self.symptom_vars.items() if variable.get()]
        if not selected:
            messagebox.showwarning("No symptoms selected", "Please select at least one symptom.")
            return

        frame = self._new_screen()
        self._heading(frame, "Rate Your Discomfort")
        tk.Label(
            frame, text="On a scale of 1 (mild) to 10 (very severe):",
            font=("Helvetica", 12), bg=self.BACKGROUND
        ).pack(pady=8)
        self.severity = tk.Scale(
            frame, from_=1, to=10, orient="horizontal", length=400,
            font=("Helvetica", 12), bg=self.BACKGROUND
        )
        self.severity.set(1)
        self.severity.pack(pady=16)
        self._button(frame, "Get General Information", self.show_recommendations)
        self._button(frame, "Back", lambda: self.show_symptoms(self.current_scenario), self.GREY)

    def show_recommendations(self):
        try:
            severity = self.service.validate_severity(self.severity.get())
            selected = [name for name, variable in self.symptom_vars.items() if variable.get()]
            recommendations = self.service.get_recommendations(self.current_scenario, selected)
        except ValueError as error:
            messagebox.showerror("Invalid input", str(error))
            return

        if self.service.requires_urgent_attention(severity):
            self.show_emergency_screen(
                "Your selected severity is high. This application cannot assess emergencies. "
                "Please seek prompt professional medical advice; if you may be in immediate danger, "
                "contact local emergency services."
            )
            return
        self.show_treatment_recommendations(recommendations)

    def show_emergency_screen(self, message=None):
        frame = self._new_screen()
        self._heading(frame, "URGENT MEDICAL ATTENTION", 20)
        if message in self.service.get_emergency_scenarios():
            explanation = (
                f"{message} can be a medical emergency. Contact local emergency "
                "services immediately or go to the nearest emergency department."
            )
        else:
            explanation = message or (
                "The selected item may describe a medical emergency. "
                "Contact local emergency services immediately or go to the nearest emergency department."
            )
        tk.Label(
            frame, text=explanation, font=("Helvetica", 13),
            bg=self.BACKGROUND, wraplength=650, justify="center"
        ).pack(pady=18)
        tk.Label(
            frame,
            text="This educational application cannot diagnose, triage, or contact emergency services.",
            font=("Helvetica", 10, "italic"), bg=self.BACKGROUND,
            wraplength=650
        ).pack(pady=8)
        self._button(frame, "Back to Main Menu", self.show_main_screen, self.GREY)

    def show_treatment_recommendations(self, recommendations):
        frame = self._new_screen()
        self._heading(frame, "General Self-Care Information")
        tk.Label(
            frame,
            text="These general suggestions are educational only, not a diagnosis or treatment plan.",
            font=("Helvetica", 10, "italic"), bg=self.BACKGROUND,
            wraplength=650
        ).pack(pady=5)

        container = tk.Frame(frame, bg=self.BACKGROUND)
        container.pack(fill="both", expand=True)
        canvas = tk.Canvas(container, bg=self.BACKGROUND, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        content = tk.Frame(canvas, bg=self.BACKGROUND)
        content.bind("<Configure>", lambda _event: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=content, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for symptom, precautions in recommendations.items():
            section = tk.LabelFrame(
                content, text=symptom, font=("Helvetica", 12, "bold"),
                bg=self.BACKGROUND, padx=10, pady=6
            )
            section.pack(fill="x", padx=8, pady=7)
            for item in precautions:
                tk.Label(
                    section, text=f"• {item}", bg=self.BACKGROUND,
                    font=("Helvetica", 10), wraplength=600, justify="left"
                ).pack(anchor="w", pady=2)

        self._button(frame, "Back to Main Menu", self.show_main_screen, self.GREY)


def main():
    root = tk.Tk()
    MedicalAdvisorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
