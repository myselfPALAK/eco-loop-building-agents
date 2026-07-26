# Eco-Loop Building Agents

This repository contains the Proof-of-Concept (PoC) for the Eco-Loop Building Agents hackathon.
It implements a closed-loop control pipeline between an EnergyPlus simulation and an AI Agent (LLM) to optimize building energy operations.

## Project Structure
- `main.py`: The actual production orchestrator that hooks into `pyenergyplus`.
- `energy_sim.py`: Contains the `pyenergyplus` API integration and state management.
- `mock_simulation.py`: A standalone mock script to test the agent and dashboard without needing EnergyPlus installed.
- `agent.py`: The Cognitive Engine that connects to an LLM (OpenAI API or local via Ollama).
- `logger.py`: Records telemetry data.
- `dashboard.py`: A Streamlit web dashboard to visualize energy savings and thermal comfort.
- `Architecture_Document.md`: Detailed explanation of the system design.

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure the AI Agent**
   - By default, it uses the `openai` Python package.
   - Set your API key as an environment variable:
     ```bash
     set OPENAI_API_KEY=your_api_key_here
     ```
   - *Alternative (Local LLM)*: If you are using Ollama, run it locally (`ollama run llama3`) and pass the URL to the main script (`--agent-url http://localhost:11434/v1`).

3. **Running the Mock Demonstration**
   If you don't have an EnergyPlus `.idf` model ready, run the mock simulation to generate data:
   ```bash
   python mock_simulation.py
   ```

4. **Running with Real EnergyPlus**
   You need EnergyPlus installed and a valid `.idf` and `.epw` file.
   ```bash
   python main.py --idf path/to/model.idf --epw path/to/weather.epw
   ```

5. **Viewing the Dashboard**
   Once simulation logs (`ai_simulation_log.csv`) are generated, launch the dashboard:
   ```bash
   streamlit run dashboard.py
   ```
