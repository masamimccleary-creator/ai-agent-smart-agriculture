# AI Agent Smart Agriculture

AI Agent Smart Agriculture is a lightweight demo project for an AI-driven farm management system. It shows how multiple agricultural agents can cooperate to analyze crop conditions, detect production risks, plan daily farm tasks, and estimate revenue.

The project is designed for course work, portfolio display, hackathon prototypes, and GitHub project demonstrations. It uses only the Python standard library, so it can run without external services.

## Project Goals

- Build a clear example of an Agent-based agriculture workflow.
- Convert farm sensor and observation data into actionable field tasks.
- Demonstrate multi-agent coordination for smart agriculture.
- Provide a simple codebase that can be extended with real AI models, IoT data, or dashboards.

## Features

- Environment analysis for temperature, humidity, and soil moisture.
- Pest and disease diagnosis from scouting indicators.
- Market analysis based on expected yield and crop price.
- Task planning that merges recommendations from multiple agents.
- JSON command-line report generation.
- Unit tests for core agent behavior and CLI output.

## Agent Design

| Agent | Responsibility |
| --- | --- |
| `EnvironmentAgent` | Detects heat stress, irrigation demand, and humidity risk. |
| `PestDiagnosisAgent` | Identifies disease and pest pressure from field observations. |
| `MarketAgent` | Estimates revenue and suggests sales timing. |
| `TaskPlannerAgent` | Converts findings into a deduplicated daily task list. |
| `FarmCoordinator` | Runs all agents and produces the final farm report. |

## Project Structure

```text
ai-agent-smart-agriculture/
  smart_agri_agents/
    agents.py
    cli.py
    models.py
  data/
    sample_farm_snapshot.json
  docs/
    architecture.md
  tests/
    test_agents.py
    test_cli.py
  README.md
  requirements.txt
```

## Quick Start

Run the demo with the included sample farm snapshot:

```bash
python -m smart_agri_agents.cli data/sample_farm_snapshot.json
```

Expected output is a JSON report containing:

- farm name and crop stage
- overall risk level
- findings from each agent
- recommended daily tasks
- revenue forecast

## Run Tests

```bash
python -m unittest discover -s tests
```

## Example Use Case

A tomato farm is entering the flowering stage. Sensors show high temperature, high humidity, and low soil moisture. Field scouting reports leaf spots and a high pest count. The coordinator runs the environment, pest, and market agents, then produces recommended actions such as irrigation, infected leaf removal, pest control, and harvest planning.

## Future Improvements

- Add image-based leaf disease recognition.
- Connect real IoT sensor streams.
- Add a web dashboard for farm managers.
- Integrate LLM-based agronomy explanations.
- Store historical reports for trend analysis.
- Support multiple crops and regional agronomy rules.

## GitHub Upload

If Git is installed locally, upload this project with:

```bash
cd ai-agent-smart-agriculture
git init
git add .
git commit -m "Initial smart agriculture agent demo"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-agent-smart-agriculture.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.
