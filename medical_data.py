"""Data and business logic for the Medical Advisor university project.

This module demonstrates classes, encapsulation, dictionaries, lists,
validation, and separation of concerns. It is educational, not clinical advice.
"""


class MedicalKnowledgeBase:
    """Stores the application's static educational content."""

    def __init__(self):
        self.wellness_tips = [
            "Drink water regularly throughout the day.",
            "Aim for a consistent, sufficient sleep routine.",
            "Eat a varied and balanced diet.",
            "Include regular physical activity in your routine.",
            "Take regular breaks from screens.",
            "Practice good personal hygiene.",
            "Maintain comfortable posture.",
            "Make time for activities that support mental well-being.",
        ]

        self.emergency_scenarios = [
            "Severe Chest Pain",
            "Difficulty Breathing",
            "High Fever with Seizures",
            "Severe Accident",
            "Unconsciousness",
        ]

        self.scenarios = {
            "Common Cold & Flu": {
                "symptoms": ["Runny Nose", "Sore Throat", "Fever", "Body Ache", "Cough"],
                "precautions": {
                    "Runny Nose": ["Use tissues and dispose of them properly", "Stay hydrated", "Rest"],
                    "Sore Throat": ["Gargle with warm salt water", "Drink warm fluids", "Rest your voice"],
                    "Fever": ["Rest", "Drink fluids", "Wear light clothing"],
                    "Body Ache": ["Get adequate rest", "Try a warm compress", "Avoid strenuous activity"],
                    "Cough": ["Stay hydrated", "Use a clean humidifier if helpful", "Avoid smoke and other irritants"],
                },
            },
            "Digestive Issues": {
                "symptoms": ["Stomach Pain", "Nausea", "Diarrhea", "Constipation", "Indigestion"],
                "precautions": {
                    "Stomach Pain": ["Avoid foods that seem to worsen symptoms", "Eat slowly", "Drink fluids"],
                    "Nausea": ["Try small, light meals", "Avoid strong smells", "Take small sips of water"],
                    "Diarrhea": ["Drink fluids to prevent dehydration", "Consider oral rehydration solution", "Choose easy-to-digest foods"],
                    "Constipation": ["Gradually increase dietary fibre", "Drink enough water", "Include regular movement"],
                    "Indigestion": ["Eat slowly", "Avoid lying down immediately after meals", "Notice and avoid trigger foods"],
                },
            },
            "Headache & Migraine": {
                "symptoms": ["Mild Headache", "Severe Headache", "Eye Strain", "Neck Pain", "Sensitivity to Light"],
                "precautions": {
                    "Mild Headache": ["Rest in a quiet place", "Stay hydrated", "Take screen breaks"],
                    "Severe Headache": ["Seek medical advice, especially if new or unusual", "Rest in a quiet, dim room if comfortable"],
                    "Eye Strain": ["Follow the 20-20-20 screen-break rule", "Adjust screen brightness", "Use comfortable lighting"],
                    "Neck Pain": ["Maintain comfortable posture", "Try gentle movement if comfortable", "Avoid sudden strenuous movements"],
                    "Sensitivity to Light": ["Reduce bright light exposure", "Lower screen brightness", "Seek medical advice if persistent or severe"],
                },
            },
            "Allergies": {
                "symptoms": ["Sneezing", "Itchy Eyes", "Skin Rash", "Runny Nose", "Coughing"],
                "precautions": {
                    "Sneezing": ["Avoid known triggers where possible", "Keep living spaces clean", "Wash hands regularly"],
                    "Itchy Eyes": ["Avoid rubbing your eyes", "Try a cool compress", "Keep hands clean"],
                    "Skin Rash": ["Avoid scratching", "Wear comfortable, loose clothing", "Seek advice if the rash spreads or worsens"],
                    "Runny Nose": ["Use tissues", "Stay hydrated", "Avoid known triggers"],
                    "Coughing": ["Stay hydrated", "Avoid smoke and other irritants", "Seek advice if persistent or worsening"],
                },
            },
        }


class MedicalAdvisorService:
    """Provides validated access to the knowledge base and recommendations."""

    def __init__(self, knowledge_base=None):
        self.knowledge_base = knowledge_base or MedicalKnowledgeBase()

    def get_wellness_tips(self):
        return list(self.knowledge_base.wellness_tips)

    def get_scenario_names(self):
        return list(self.knowledge_base.scenarios.keys())

    def get_emergency_scenarios(self):
        return list(self.knowledge_base.emergency_scenarios)

    def get_symptoms(self, scenario):
        if scenario not in self.knowledge_base.scenarios:
            raise ValueError("Unknown scenario.")
        return list(self.knowledge_base.scenarios[scenario]["symptoms"])

    def get_recommendations(self, scenario, selected_symptoms):
        """Return precautions for selected symptoms; reject invalid selections."""
        if scenario not in self.knowledge_base.scenarios:
            raise ValueError("Please select a valid scenario.")

        if not selected_symptoms:
            raise ValueError("Please select at least one symptom.")

        valid_symptoms = self.knowledge_base.scenarios[scenario]["symptoms"]
        invalid = [item for item in selected_symptoms if item not in valid_symptoms]
        if invalid:
            raise ValueError("One or more symptoms do not belong to this scenario.")

        precautions = self.knowledge_base.scenarios[scenario]["precautions"]
        return {
            symptom: list(precautions.get(symptom, []))
            for symptom in selected_symptoms
        }

    @staticmethod
    def validate_severity(severity):
        try:
            value = int(severity)
        except (TypeError, ValueError):
            raise ValueError("Severity must be a whole number from 1 to 10.") from None

        if not 1 <= value <= 10:
            raise ValueError("Severity must be between 1 and 10.")
        return value

    def requires_urgent_attention(self, severity):
        """A simple educational threshold; it is not medical triage."""
        return self.validate_severity(severity) >= 8
