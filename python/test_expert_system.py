"""Basic tests: run with  python -m unittest  (from inside the python folder)."""
import unittest
from car_diagnosis_expert_system import diagnose


class DiagnosisTests(unittest.TestCase):
    def top(self, facts):
        results, _ = diagnose(facts)
        return results[0]

    def test_coolant_leak(self):
        fault, cf = self.top({"overheating": 1.0, "coolant_low": 1.0,
                              "steam_hood": 1.0, "white_smoke": 0.5})
        self.assertEqual(fault, "Coolant leak")
        self.assertAlmostEqual(cf, 0.93, places=2)

    def test_worn_brake_pads(self):
        fault, cf = self.top({"grinding_brake": 1.0})
        self.assertEqual(fault, "Worn brake pads")
        self.assertAlmostEqual(cf, 0.90, places=2)

    def test_weak_battery(self):
        fault, cf = self.top({"slow_crank": 1.0, "dim_lights": 1.0})
        self.assertEqual(fault, "Weak or dead battery")
        self.assertAlmostEqual(cf, 0.85, places=2)

    def test_no_symptoms_gives_no_diagnosis(self):
        results, _ = diagnose({})
        self.assertEqual(results, [])

    def test_sometimes_is_weaker_than_yes(self):
        _, yes = self.top({"grinding_brake": 1.0})
        _, maybe = self.top({"grinding_brake": 0.5})
        self.assertGreater(yes, maybe)


if __name__ == "__main__":
    unittest.main()
