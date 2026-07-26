import time
import random
from agent import EcoLoopAgent
from logger import SimLogger

def run_mock_simulation():
    print("Initializing Mock Simulation (No EnergyPlus required)...")
    
    agent = EcoLoopAgent() # Defaults to GPT-3.5 or whatever is configured
    logger = SimLogger("ai_simulation_log.csv")
    
    indoor_temp = 22.0
    energy_consumption = 0.0
    
    print("Starting simulation loop for 24 hours...")
    for hour in range(24):
        # Simulate environment
        outdoor_temp = 15.0 + 10.0 * (0.5 - abs((hour - 14) / 24.0)) # Peaks around 14:00
        
        # Determine setpoint via AI
        print(f"\n--- Hour {hour} ---")
        setpoint, reasoning = agent.decide_setpoint(indoor_temp, outdoor_temp, energy_consumption, hour)
        
        # Simulate building physics response to setpoint
        # If indoor is warmer than setpoint, we cool it (costs energy)
        if indoor_temp > setpoint:
            cooling_effect = (indoor_temp - setpoint) * 0.5
            indoor_temp -= cooling_effect
            energy_consumption = cooling_effect * 2.5 # arbitrary conversion
        else:
            energy_consumption = 0.5 # standby power
            
        # Add random noise and outdoor influence
        indoor_temp += (outdoor_temp - indoor_temp) * 0.1 + random.uniform(-0.2, 0.2)
        
        logger.log_state(hour, indoor_temp, outdoor_temp, energy_consumption, setpoint, reasoning)
        print(f"Action taken: {reasoning}")
        print(f"Result -> Indoor Temp: {indoor_temp:.2f}C, Energy: {energy_consumption:.2f}kWh")
        
        time.sleep(1) # simulate some processing time
        
    print("\nMock simulation complete! You can now run the dashboard.")

if __name__ == "__main__":
    run_mock_simulation()
