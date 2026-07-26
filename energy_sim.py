import sys
import os

try:
    from pyenergyplus.api import EnergyPlusAPI
except ImportError:
    print("Warning: pyenergyplus not found. Please install EnergyPlus and add its path to your environment, or install pyenergyplus via pip if available for your version.")
    EnergyPlusAPI = None

class EnergySimRunner:
    def __init__(self, idf_path, epw_path, agent, logger):
        self.idf_path = idf_path
        self.epw_path = epw_path
        self.agent = agent
        self.logger = logger
        
        if not EnergyPlusAPI:
            raise RuntimeError("pyenergyplus API is not available.")
            
        self.api = EnergyPlusAPI()
        self.state = self.api.state_manager.new_state()
        
        # Handles for variables and actuators
        self.handles_initialized = False
        self.outdoor_temp_handle = -1
        self.indoor_temp_handle = -1
        self.cooling_setpoint_actuator = -1
        self.energy_meter_handle = -1
        
        # State variables
        self.current_setpoint = 24.0 # Baseline

    def _init_handles(self):
        if not self.handles_initialized:
            # Note: The exact names of these variables depend heavily on your specific .idf file.
            # These are placeholder names that you will likely need to adjust to match your model.
            
            # Example: Environment variables
            self.outdoor_temp_handle = self.api.exchange.get_variable_handle(self.state, "Site Outdoor Air Drybulb Temperature", "Environment")
            
            # Example: Zone temperature (replace 'ZONE 1' with your zone name)
            self.indoor_temp_handle = self.api.exchange.get_variable_handle(self.state, "Zone Mean Air Temperature", "ZONE 1")
            
            # Example: Meter for cooling electricity
            self.energy_meter_handle = self.api.exchange.get_meter_handle(self.state, "Cooling:Electricity")
            
            # Example: Actuator for zone cooling setpoint
            # You must have an EnergyManagementSystem:Actuator setup in your IDF for this to work
            self.cooling_setpoint_actuator = self.api.exchange.get_actuator_handle(self.state, "Zone Temperature Control", "Cooling Setpoint", "ZONE 1")
            
            if self.outdoor_temp_handle != -1 and self.indoor_temp_handle != -1:
                self.handles_initialized = True
            else:
                print("Warning: Failed to initialize some handles. Check variable names in your IDF.")

    def callback_function(self, state_arg):
        # Only run during the actual sizing/simulation period (not during warmup)
        if not self.api.exchange.api_data_fully_ready(state_arg):
            return
            
        self._init_handles()
        
        if not self.handles_initialized:
            return
            
        # Get current state
        hour = self.api.exchange.hour(state_arg)
        outdoor_temp = self.api.exchange.get_variable_value(state_arg, self.outdoor_temp_handle)
        indoor_temp = self.api.exchange.get_variable_value(state_arg, self.indoor_temp_handle)
        energy = self.api.exchange.get_meter_value(state_arg, self.energy_meter_handle) / 3600000.0 # J to kWh
        
        # Let the AI Agent decide the new setpoint
        new_setpoint, reasoning = self.agent.decide_setpoint(indoor_temp, outdoor_temp, energy, hour)
        self.current_setpoint = new_setpoint
        
        # Inject the new setpoint back into EnergyPlus
        if self.cooling_setpoint_actuator != -1:
            self.api.exchange.set_actuator_value(state_arg, self.cooling_setpoint_actuator, self.current_setpoint)
        
        # Log the state and decision
        self.logger.log_state(hour, indoor_temp, outdoor_temp, energy, self.current_setpoint, reasoning)
        
        print(f"[Hour {hour:02d}] Indoor: {indoor_temp:.1f}C | Setpoint: {self.current_setpoint:.1f}C | Action: {reasoning}")

    def run(self):
        # Register the callback for the beginning of each zone timestep
        self.api.runtime.callback_begin_zone_timestep_after_init_heat_balance(self.state, self.callback_function)
        
        print(f"Starting Simulation with IDF: {self.idf_path} and EPW: {self.epw_path}")
        
        # Run EnergyPlus
        # The arguments passed here are equivalent to command-line arguments for energyplus
        result = self.api.runtime.run_energyplus(
            self.state,
            [
                "-w", self.epw_path,
                "-d", "output",
                self.idf_path
            ]
        )
        
        if result == 0:
            print("Simulation completed successfully.")
        else:
            print(f"Simulation failed with code {result}.")
            
        # Clean up
        self.api.state_manager.delete_state(self.state)
