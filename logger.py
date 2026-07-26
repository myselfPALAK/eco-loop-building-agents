import csv
import os
from datetime import datetime

class SimLogger:
    def __init__(self, log_file="simulation_log.csv"):
        self.log_file = log_file
        self.headers = [
            "timestamp", "hour", "indoor_temp", "outdoor_temp", 
            "energy_consumption", "setpoint", "reasoning"
        ]
        
        # Initialize file with headers
        with open(self.log_file, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(self.headers)

    def log_state(self, hour, indoor_temp, outdoor_temp, energy_consumption, setpoint, reasoning):
        timestamp = datetime.now().isoformat()
        row = [
            timestamp, hour, round(indoor_temp, 2), round(outdoor_temp, 2), 
            round(energy_consumption, 4), round(setpoint, 2), reasoning
        ]
        
        with open(self.log_file, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(row)
