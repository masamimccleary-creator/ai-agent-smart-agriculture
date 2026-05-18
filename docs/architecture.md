# Architecture

This project uses a simple coordinator-and-agent architecture.

## Data Flow

1. A farm snapshot is loaded from JSON.
2. `FarmCoordinator` sends the snapshot to each analysis agent.
3. Each agent returns structured findings, risk level, and recommendations.
4. `TaskPlannerAgent` merges recommendations into a daily task list.
5. The coordinator returns a final JSON-compatible report.

## Core Model

`FarmSnapshot` is the input data contract. It contains:

- farm and crop information
- growth stage
- environmental readings
- field scouting observations
- market and yield assumptions

`AgentAnalysis` is the output contract for each specialist agent. It contains:

- agent name
- risk level
- findings
- recommendations

## Why This Design

The project separates responsibilities so each agent can be improved independently. For example, `PestDiagnosisAgent` can later use a computer vision model, while `EnvironmentAgent` can connect to live sensor data. The coordinator does not need to know how each analysis is produced.

## Extension Ideas

- Replace rule-based analysis with machine learning models.
- Add confidence scores to each finding.
- Save generated reports to a database.
- Add region-specific agronomy thresholds.
- Add a REST API for mobile or web clients.
