from dataclasses import dataclass


@dataclass(frozen=True)
class FarmSnapshot:
    farm_name: str
    crop: str
    growth_stage: str
    temperature_c: float
    humidity_percent: float
    soil_moisture_percent: float
    leaf_spots: bool
    pest_count: int
    market_price_per_kg: float
    expected_yield_kg: float


@dataclass(frozen=True)
class AgentAnalysis:
    agent: str
    risk_level: str
    findings: list[str]
    recommendations: list[str]
