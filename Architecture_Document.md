# System Architecture Document

## Eco-Loop Building Agents

### Overview
This project implements a Physical AI Proof-of-Concept (PoC) that connects an EnergyPlus building simulation with an autonomous Large Language Model (LLM). This closed-loop pipeline streams live building physics data to the LLM, which reasons about thermal comfort and energy costs, and subsequently injects control commands (temperature setpoints) back into the simulation environment.

### 1. Tool-Calling Architecture & Communication Bus
- **Simulation Interface**: We use `pyenergyplus` to launch the EnergyPlus simulation as a library, enabling fine-grained, timestep-by-timestep control over the simulation engine.
- **The Loop**: A callback is registered (`callback_begin_zone_timestep_after_init_heat_balance`) which pauses the simulation at each timestep to evaluate state.
- **State Extraction**: The Python layer queries EnergyPlus handles for the current indoor temperature, outdoor temperature, and cooling electricity consumption.
- **Agent Invocation**: This state data is packaged and sent to the `EcoLoopAgent`, which acts as the cognitive engine. 
- **Forward Injection**: The Agent returns a numeric setpoint. The Python layer injects this back into the EnergyPlus simulation state using the Actuator handle, actively overriding the baseline schedule.

### 2. Prompt Engineering Strategies
- **Role and Constraints**: The system prompt strictly defines the AI's role (HVAC manager) and hard bounds on safety and comfort (e.g., maintaining 20-24°C).
- **Structured JSON Outputs**: To ensure the simulation doesn't crash from unstructured text, the LLM is prompted to respond purely in JSON with specific keys (`reasoning` and `setpoint`).
- **Chain of Thought (Implicit)**: By requiring the LLM to output the `reasoning` key before the `setpoint` key, we force a miniature chain-of-thought analysis step before generating the final action, which improves the quality of the setpoint decision.

### 3. Latency & Robustness Management
- **API and Local Fallbacks**: The agent class uses the standard `openai` library structure, which natively supports pointing to local, low-latency instances like Ollama via `base_url`. 
- **Graceful Error Handling**: If the LLM call times out, hallucinates, or returns invalid JSON, the orchestrator catches the exception and injects a "safe baseline" setpoint (24.0°C), ensuring the simulation time horizon executes without crashing.
- **Boundary Clamping**: Before injection, the numeric output is clamped within a hardcoded acceptable range (18.0 - 26.0) to prevent hallucinated extreme values from destroying the building model state.

### 4. Handling Simulation Logs
- A lightweight, asynchronous logger writes the state vector and the AI's reasoning to a CSV stream at every evaluation tick. This avoids storing massive data structures in RAM over long time horizons. 
- A Streamlit dashboard reads this CSV, decoupling the visualization layer from the simulation run-time to prevent blocking operations.
