import os
import sys
import types
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import ai_advisor


class TestAiAdvisor(unittest.TestCase):
    def test_build_plan_includes_sections_and_direct_impact(self):
        profile = {
            "location": "Delhi NCR (Rohini / North Delhi)",
            "conditions": "Severe winter smog (AQI 430)",
            "household": "Family of 4 with child and grandparent",
            "routine": "7:30 AM school drop-off, evening walk",
            "focus": "Protect vulnerable members and cut emissions",
        }
        plan = ai_advisor._build_plan(profile, "Test mode")

        self.assertIn("1. Low-Emission Daily Routines", plan)
        self.assertIn("2. Indoor Air Quality Hacks", plan)
        self.assertIn("3. Sustainable Alternatives", plan)
        self.assertIn("Direct Impact:", plan)
        self.assertIn("Delhi NCR (Rohini / North Delhi)", plan)

    def test_generate_plan_uses_defaults_when_fields_missing(self):
        with patch.dict(os.environ, {"USE_LIVE_GEMINI": "0"}, clear=False):
            plan = ai_advisor.generate_air_quality_plan({})

        self.assertIn("your area", plan)
        self.assertIn("1. Low-Emission Daily Routines", plan)
        self.assertIn("Direct Impact:", plan)

    def test_generate_plan_falls_back_when_live_call_fails(self):
        fake_genai = types.SimpleNamespace(
            Client=MagicMock(side_effect=RuntimeError("503 service unavailable"))
        )
        fake_types = types.SimpleNamespace(GenerateContentConfig=MagicMock())
        fake_google = types.SimpleNamespace(genai=fake_genai)

        with patch.dict(
            os.environ,
            {"USE_LIVE_GEMINI": "1", "GEMINI_API_KEY": "test-key"},
            clear=False,
        ), patch.dict(
            sys.modules,
            {
                "google": fake_google,
                "google.genai": fake_genai,
                "google.genai.types": fake_types,
            },
        ):
            plan = ai_advisor.generate_air_quality_plan(
                {"location": "Bengaluru", "conditions": "High traffic dust"}
            )

        self.assertIn("Bengaluru", plan)
        self.assertIn("1. Low-Emission Daily Routines", plan)
        self.assertIn("Direct Impact:", plan)


if __name__ == "__main__":
    unittest.main()
