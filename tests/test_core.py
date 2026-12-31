import json
import math
import subprocess
import sys
import unittest

from philapis.core import STAGES, simulate


class TestLivingStoneSeed(unittest.TestCase):
    def test_four_stages_and_provenance(self):
        events = simulate()
        self.assertEqual([e.stage for e in events], list(STAGES))
        self.assertTrue(all(e.evidence_status == "proposed" for e in events))
        self.assertTrue(all(e.source.startswith("synthetic:") for e in events))
        self.assertTrue(all(not e.consent for e in events))

    def test_toy_error_decreases(self):
        events = simulate()
        self.assertTrue(all(e.metric["error_after"] <= e.metric["error_before"] for e in events))
        self.assertGreater(events[-1].metric["error_before"], events[-1].metric["error_after"])

    def test_validation(self):
        for gain in [0, -1, 1.01, math.inf, math.nan]:
            with self.subTest(gain=gain):
                with self.assertRaises(ValueError):
                    simulate(gain=gain)

    def test_json_export(self):
        payload = json.dumps([e.to_dict() for e in simulate()])
        self.assertEqual(len(json.loads(payload)), 4)

    def test_module_cli(self):
        proc = subprocess.run(
            [sys.executable, "-m", "philapis", "demo"],
            capture_output=True, text=True, check=True
        )
        self.assertEqual(len(proc.stdout.strip().splitlines()), 4)


if __name__ == "__main__":
    unittest.main()
