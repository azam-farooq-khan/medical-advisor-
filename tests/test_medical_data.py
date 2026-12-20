"""Unit tests for the Medical Advisor service layer."""

import unittest

from medical_data import MedicalAdvisorService


class TestMedicalAdvisorService(unittest.TestCase):
    def setUp(self):
        self.service = MedicalAdvisorService()

    def test_scenario_names_are_available(self):
        self.assertIn("Common Cold & Flu", self.service.get_scenario_names())

    def test_get_symptoms_for_known_scenario(self):
        self.assertIn("Sneezing", self.service.get_symptoms("Allergies"))

    def test_unknown_scenario_is_rejected(self):
        with self.assertRaises(ValueError):
            self.service.get_symptoms("Unknown")

    def test_empty_symptom_selection_is_rejected(self):
        with self.assertRaises(ValueError):
            self.service.get_recommendations("Allergies", [])

    def test_symptom_from_another_scenario_is_rejected(self):
        with self.assertRaises(ValueError):
            self.service.get_recommendations("Allergies", ["Stomach Pain"])

    def test_recommendations_for_selected_symptom(self):
        result = self.service.get_recommendations("Allergies", ["Sneezing"])
        self.assertIn("Sneezing", result)
        self.assertTrue(result["Sneezing"])

    def test_severity_validation(self):
        self.assertEqual(self.service.validate_severity("5"), 5)
        for invalid in (0, 11, "high", None):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    self.service.validate_severity(invalid)

    def test_urgent_attention_threshold(self):
        self.assertFalse(self.service.requires_urgent_attention(7))
        self.assertTrue(self.service.requires_urgent_attention(8))


if __name__ == "__main__":
    unittest.main()
