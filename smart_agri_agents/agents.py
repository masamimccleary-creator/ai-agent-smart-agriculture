from smart_agri_agents.models import AgentAnalysis, FarmSnapshot


RISK_SCORE = {"low": 1, "medium": 2, "high": 3}


class EnvironmentAgent:
    name = "EnvironmentAgent"

    def analyze(self, snapshot: FarmSnapshot) -> AgentAnalysis:
        findings: list[str] = []
        recommendations: list[str] = []
        risk_level = "low"

        if snapshot.temperature_c >= 33:
            findings.append("heat stress")
            recommendations.append("Add shade ventilation and avoid pesticide spraying at noon")
            risk_level = "medium"

        if snapshot.soil_moisture_percent < 28:
            findings.append("irrigation needed")
            recommendations.append("Start drip irrigation before noon")
            risk_level = "high" if snapshot.temperature_c >= 33 else "medium"

        if snapshot.humidity_percent >= 80:
            findings.append("high humidity")
            recommendations.append("Improve airflow to reduce fungal disease risk")
            risk_level = "high" if risk_level == "medium" else risk_level

        if not findings:
            findings.append("environment stable")
            recommendations.append("Keep routine monitoring schedule")

        return AgentAnalysis(self.name, risk_level, findings, recommendations)


class PestDiagnosisAgent:
    name = "PestDiagnosisAgent"

    def analyze(self, snapshot: FarmSnapshot) -> AgentAnalysis:
        findings: list[str] = []
        recommendations: list[str] = []
        risk_level = "low"

        if snapshot.leaf_spots:
            findings.append("possible fungal disease")
            recommendations.append("Scout affected rows and remove severely infected leaves")
            risk_level = "medium"

        if snapshot.pest_count >= 15:
            findings.append("pest pressure")
            recommendations.append("Apply integrated pest management treatment")
            risk_level = "high"
        elif snapshot.pest_count >= 5:
            findings.append("early pest activity")
            recommendations.append("Place sticky traps and inspect field borders")
            risk_level = "medium"

        if not findings:
            findings.append("no visible pest or disease pressure")
            recommendations.append("Continue weekly scouting")

        return AgentAnalysis(self.name, risk_level, findings, recommendations)


class MarketAgent:
    name = "MarketAgent"

    def analyze(self, snapshot: FarmSnapshot) -> AgentAnalysis:
        revenue = snapshot.market_price_per_kg * snapshot.expected_yield_kg
        if snapshot.market_price_per_kg >= 5:
            return AgentAnalysis(
                self.name,
                "low",
                ["favorable market price"],
                [f"Prepare harvest and sales plan for forecast revenue {revenue:.2f}"],
            )

        return AgentAnalysis(
            self.name,
            "medium",
            ["market price below target"],
            ["Delay non-urgent harvest or seek contract buyers"],
        )


class TaskPlannerAgent:
    name = "TaskPlannerAgent"

    def plan(self, snapshot: FarmSnapshot, analyses: list[AgentAnalysis]) -> list[str]:
        del snapshot
        tasks: list[str] = []
        for analysis in analyses:
            for recommendation in analysis.recommendations:
                if recommendation not in tasks:
                    tasks.append(recommendation)

        return tasks


class FarmCoordinator:
    def __init__(self) -> None:
        self.analysis_agents = [
            EnvironmentAgent(),
            PestDiagnosisAgent(),
            MarketAgent(),
        ]
        self.task_planner = TaskPlannerAgent()

    def run(self, snapshot: FarmSnapshot) -> dict:
        analyses = [agent.analyze(snapshot) for agent in self.analysis_agents]
        highest_risk = max(analyses, key=lambda item: RISK_SCORE[item.risk_level]).risk_level

        return {
            "farm_name": snapshot.farm_name,
            "crop": snapshot.crop,
            "growth_stage": snapshot.growth_stage,
            "overall_risk": highest_risk,
            "agent_findings": [
                {
                    "agent": analysis.agent,
                    "risk_level": analysis.risk_level,
                    "findings": analysis.findings,
                    "recommendations": analysis.recommendations,
                }
                for analysis in analyses
            ],
            "recommended_tasks": self.task_planner.plan(snapshot, analyses),
            "revenue_forecast": round(snapshot.market_price_per_kg * snapshot.expected_yield_kg, 2),
        }
