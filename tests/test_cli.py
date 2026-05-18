import json
import subprocess
import sys
import unittest
from pathlib import Path


class CliTests(unittest.TestCase):
    def test_cli_generates_json_report_from_sample_data(self):
        project_root = Path(__file__).resolve().parents[1]
        data_file = project_root / "data" / "sample_farm_snapshot.json"

        result = subprocess.run(
            [sys.executable, "-m", "smart_agri_agents.cli", str(data_file)],
            cwd=project_root,
            check=True,
            capture_output=True,
            text=True,
        )

        report = json.loads(result.stdout)
        self.assertEqual(report["farm_name"], "Green Valley Demo Farm")
        self.assertEqual(report["overall_risk"], "high")
        self.assertTrue(report["recommended_tasks"])


if __name__ == "__main__":
    unittest.main()
