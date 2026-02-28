import pandas as pd
import numpy as np

class SmartFactoryAnalytics:
    def __init__(self, cp_fluid=4.18): 
        self.cp_fluid = cp_fluid  # Specific heat capacity (e.g., Water)
        self.efficiency_threshold = 0.85

    def analyze_thermal_efficiency(self, flow_rate, temp_in, temp_out, power_consumed):
        """
        Applies Energy Balance principles to detect losses.
        Units: flow (kg/s), temps (C), power (kW)
        """
        # 1. Calculate Theoretical Energy Required (System Dynamics)
        delta_t = temp_out - temp_in
        theoretical_q = flow_rate * self.cp_fluid * delta_t
        
        # 2. Calculate Real-time Efficiency
        # (Avoid division by zero if power is 0)
        efficiency = theoretical_q / power_consumed if power_consumed > 0 else 0
        
        # 3. Decision Logic (Actionable Recommendations)
        status = "Optimal"
        recommendation = "None"
        
        if efficiency < self.efficiency_threshold:
            status = "Inefficient"
            recommendation = "Check for pipe scaling or insulation degradation."
        elif efficiency > 1.02: # Physics check: Energy cannot be created
            status = "Sensor Error"
            recommendation = "Recalibrate thermal sensors or flow meter."

        return {
            "Theoretical_Q_kW": round(theoretical_q, 2),
            "Efficiency": round(efficiency, 2),
            "Status": status,
            "Recommendation": recommendation
        }

# --- Simulation: Processing Factory Data ---
factory_data = {
    'timestamp': pd.date_range(start='2026-02-28', periods=3, freq='h'),
    'flow_rate': [2.5, 2.5, 2.1],    # kg/s
    'temp_in': [20, 20, 22],        # Celsius
    'temp_out': [80, 80, 75],       # Celsius
    'power_input': [650, 800, 500]  # kW (Actual sensor reading)
}

df = pd.DataFrame(factory_data)
engine = SmartFactoryAnalytics()

# Apply the engineering model to every row of factory data
results = df.apply(lambda x: engine.analyze_thermal_efficiency(
    x['flow_rate'], x['temp_in'], x['temp_out'], x['power_input']), axis=1)

# Display Results
analysis_df = pd.concat([df, pd.DataFrame(list(results))], axis=1)
print(analysis_df[['timestamp', 'Efficiency', 'Status', 'Recommendation']])
