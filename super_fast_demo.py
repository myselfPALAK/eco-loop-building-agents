import time
import random

def run_fast_demo():
    print("--- 🚀 FAST DEMO: ECO-LOOP AI PIPELINE ---")
    indoor_temp = 22.0
    energy_consumption = 0.0
    
    for hour in range(24):
        # Simulate environment
        outdoor_temp = 15.0 + 10.0 * (0.5 - abs((hour - 14) / 24.0))
        
        # Simulate AI Agent Decision (Mocked for speed)
        # If it gets too hot, setpoint goes down. If cold, setpoint goes up.
        setpoint = 22.0
        reasoning = "Maintaining optimal baseline comfort."
        if indoor_temp > 23.5:
            setpoint = 21.0
            reasoning = "Temperature nearing upper bound. Lowering setpoint to cool down."
        elif indoor_temp < 20.5:
            setpoint = 23.0
            reasoning = "Temperature nearing lower bound. Raising setpoint to save energy."
            
        # Simulate building physics response
        if indoor_temp > setpoint:
            cooling_effect = (indoor_temp - setpoint) * 0.5
            indoor_temp -= cooling_effect
            energy_consumption = cooling_effect * 2.5
        else:
            energy_consumption = 0.5 # standby
            
        indoor_temp += (outdoor_temp - indoor_temp) * 0.1 + random.uniform(-0.2, 0.2)
        
        print(f"[Hour {hour:02d}] Indoor: {indoor_temp:.1f}°C | Outdoor: {outdoor_temp:.1f}°C")
        print(f"         AI Decision -> Setpoint: {setpoint:.1f}°C | Reason: {reasoning}")
        print(f"         Energy Used -> {energy_consumption:.2f} kWh\n")
        
        time.sleep(0.3) # Fast execution

if __name__ == "__main__":
    run_fast_demo()
