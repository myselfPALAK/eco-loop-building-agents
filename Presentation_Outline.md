# Eco-Loop Building Agents: Presentation Outline

*Copy and paste these points into your presentation template for the final submission.*

## Slide 1: Title Slide
- **Project Name:** Eco-Loop Building Agents
- **Team Name:** [Your Team Name]
- **Tagline:** Autonomous Closed-Loop HVAC Control using Physical AI & Open-Source LLMs

## Slide 2: The Problem
- **Context:** Buildings consume ~40% of global energy. Traditional BMS systems rely on rigid schedules.
- **Challenge:** Passive buildings fail to adapt dynamically to real-time weather and occupancy, wasting energy.
- **Goal:** Transform a building into an active, self-correcting agent that optimizes its own energy use while maintaining thermal comfort.

## Slide 3: Technical Architecture (The Solution)
- **Simulation Sandbox:** EnergyPlus (managed via `pyenergyplus`).
- **Cognitive Brain:** Open-Source LLM (e.g., Llama 3 via Ollama) / OpenAI API.
- **Communication Bus:** Custom Python orchestrator.
- **The Loop:**
  1. **Feedback:** Extract real-time temperature & energy metrics at each timestep.
  2. **Reasoning:** LLM evaluates state against predefined 20-24°C comfort boundaries.
  3. **Forward Injection:** Agent computes the optimal HVAC cooling setpoint, dynamically injecting it back into the simulation to override baseline schedules.

## Slide 4: System Integration & Latency
- **Robustness:** Built-in fault tolerance. If the LLM hallucinates or times out, the system defaults to a safe 24.0°C baseline to prevent simulation crashes.
- **Prompt Engineering:** Enforced JSON outputs with an implicit Chain-of-Thought ("reasoning" key must precede "setpoint" key) to ensure stable, numerical setpoints.
- **Latency Management:** Decoupled the logging mechanism. Fast local LLM evaluation ensures the simulation isn't bottlenecked by reasoning overhead.

## Slide 5: Results & Energy Efficiency (The Dashboard)
- *(Insert Screenshot of your Streamlit Dashboard here)*
- **Comfort:** The AI successfully kept indoor temperatures within the target bounds (20°C - 24°C).
- **Energy Savings:** By dynamically adjusting the setpoint based on thermal momentum rather than a flat schedule, the AI-driven loop achieved quantifiable kWh savings against the standard baseline. 

## Slide 6: Demo Video Outline (For your 3-minute recording)
- **0:00 - 0:30:** Briefly explain the architecture diagram.
- **0:30 - 1:30:** Show the terminal running the simulation, highlighting the real-time feedback loop and the AI's "Reasoning" logs printing out.
- **1:30 - 2:30:** Open the Streamlit Dashboard, showing the graph of indoor temperature reacting to the AI's setpoint changes.
- **2:30 - 3:00:** Conclude with the final energy savings metrics.

## Slide 7: Conclusion
- **Impact:** Demonstrated a viable paradigm shift from passive scheduling to active, AI-driven physical optimization.
- **Future Work:** Integrating multi-zone complexities, live occupancy sensor feeds, and dynamic grid pricing into the LLM's prompt.
