import json
from openai import OpenAI

class EcoLoopAgent:
    def __init__(self, model_name="gpt-3.5-turbo", base_url=None, api_key="dummy_key_if_local"):
        # For local LLMs like Ollama, you would pass base_url="http://localhost:11434/v1"
        self.client = OpenAI(base_url=base_url, api_key=api_key)
        self.model_name = model_name
        
        self.system_prompt = """
        You are an autonomous AI agent managing a smart building's HVAC system.
        Your goal is to minimize energy consumption while keeping the indoor temperature within the comfort range of 20.0°C to 24.0°C.
        You will receive the current state of the building, including:
        - Current Indoor Temperature (C)
        - Outdoor Temperature (C)
        - Current Energy Consumption (kWh)
        - Time of Day (Hour)
        
        Analyze the data and decide on the next HVAC cooling setpoint.
        Respond ONLY with a valid JSON object containing:
        - "reasoning": A brief explanation of why you are setting this temperature.
        - "setpoint": A float value between 18.0 and 26.0 representing the new target cooling setpoint in Celsius.
        """

    def decide_setpoint(self, indoor_temp, outdoor_temp, energy_kwh, hour):
        user_prompt = f"""
        Current State:
        - Indoor Temp: {indoor_temp:.2f} C
        - Outdoor Temp: {outdoor_temp:.2f} C
        - Energy Consumed: {energy_kwh:.2f} kWh
        - Hour of Day: {hour}
        
        Provide the next cooling setpoint in JSON format.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={ "type": "json_object" },
                temperature=0.3,
                max_tokens=150
            )
            
            result = json.loads(response.choices[0].message.content)
            setpoint = float(result.get("setpoint", 24.0)) # Default to 24.0 if not found
            
            # Constrain the setpoint for safety
            setpoint = max(18.0, min(26.0, setpoint))
            
            return setpoint, result.get("reasoning", "")
        except Exception as e:
            print(f"[Agent Error] {e}. Defaulting to baseline setpoint 24.0 C")
            # MOCK LOGIC FOR DEMONSTRATION IF API FAILS
            setp = 24.0
            reason = "Maintaining baseline"
            if indoor_temp > 23.5:
                setp = 21.0
                reason = "Too hot, lowering setpoint"
            elif indoor_temp < 20.5:
                setp = 24.0
                reason = "Too cold, raising setpoint to save energy"
            return setp, reason
