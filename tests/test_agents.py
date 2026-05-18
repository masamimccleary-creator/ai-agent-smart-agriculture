import unittest

from smart_agri_agents.agents import EnvironmentAgent, FarmCoordinator, PestDiagnosisAgent, TaskPlannerAgent
from smart_agri_agents.models import FarmSnapshot


def sample_snapshot() -> FarmSnapshot:
    return FarmSnapshot(
        farm_name="Green Valley Demo Farm",
        crop="tomato",
        growth_stage="flowering",
        temperature_c=34.5,
        humidity_percent=82,
        soil_moisture_percent=22,
        leaf_spots=True,
        pest_count=18,
        market_price_per_kg=5.8,
        expected_yield_kg=1800,
    )


class AgentTests(unittest.TestCase):
    def test_environment_agent_flags_heat_and_irrigation_risk(self):
        result = EnvironmentAgent().analyze(sample_snapshot())

        self.assertEqual(result.risk_level, "high")
        self.assertIn("heat stress", result.findings)
        self.assertIn("irrigation needed", result.findings)

    def test_pest_agent_recommends_control_when_leaf_spots_and_pests_exist(self):
        result = PestDiagnosisAgent().analyze(sample_snapshot())

        self.assertEqual(result.risk_level, "high")
        self.assertIn("possible fungal disease", result.findings)
        self.assertIn("pest pressure", result.findings)

    def test_task_planner_turns_findings_into_daily_tasks(self):
        analyses = [
            EnvironmentAgent().analyze(sample_snapshot()),
            PestDiagnosisAgent().analyze(sample_snapshot()),
        ]

        tasks = TaskPlannerAgent().plan(sample_snapshot(), analyses)

        self.assertIn("Start drip irrigation before noon", tasks)
        self.assertIn("Scout affected rows and remove severely infected leaves", tasks)
        self.assertIn("Apply integrated pest management treatment", tasks)

    def test_coordinator_builds_actionable_report(self):
        report = FarmCoordinator().run(sample_snapshot())

        self.assertEqual(report["farm_name"], "Green Valley Demo Farm")
        self.assertEqual(report["overall_risk"], "high")
        self.assertIn("Start drip irrigation before noon", report["recommended_tasks"])
        self.assertEqual(report["revenue_forecast"], 10440.0)


if __name__ == "__main__":
    unittest.main()
