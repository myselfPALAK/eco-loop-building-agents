import os
import argparse
from agent import EcoLoopAgent
from logger import SimLogger
from energy_sim import EnergySimRunner

def main():
    parser = argparse.ArgumentParser(description="Eco-Loop Building Agents PoC")
    parser.add_argument("--idf", type=str, default="model.idf", help="Path to the EnergyPlus IDF file")
    parser.add_argument("--epw", type=str, default="weather.epw", help="Path to the EnergyPlus EPW file")
    parser.add_argument("--agent-url", type=str, default=None, help="Base URL for local LLM (e.g., http://localhost:11434/v1 for Ollama)")
    parser.add_argument("--agent-model", type=str, default="gpt-3.5-turbo", help="Model name to use for the agent")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.idf) or not os.path.exists(args.epw):
        print(f"Error: Required files not found. Ensure '{args.idf}' and '{args.epw}' exist in the directory.")
        print("For the hackathon PoC, you must provide a valid EnergyPlus model and weather file.")
        return

    print("Initializing Eco-Loop AI Agent...")
    # Initialize the LLM Agent
    # If agent-url is provided, it configures for a local API (like Ollama). 
    # Otherwise it defaults to standard OpenAI API (requires OPENAI_API_KEY env var)
    agent = EcoLoopAgent(model_name=args.agent_model, base_url=args.agent_url)
    
    print("Initializing Logger...")
    logger = SimLogger("ai_simulation_log.csv")
    
    print("Initializing Simulation Environment...")
    try:
        runner = EnergySimRunner(args.idf, args.epw, agent, logger)
        runner.run()
    except Exception as e:
        print(f"Failed to start simulation: {e}")

if __name__ == "__main__":
    main()
