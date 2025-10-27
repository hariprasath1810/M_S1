import random
from datetime import datetime, timedelta

def generate_synthetic_data():
    """
    Generates synthetic data for the entire dashboard.
    """
    return {
        "ai_analysis": generate_ai_analysis_data(),
        "workforce_heatmap": generate_workforce_heatmap_data(),
        "demand_forecast": generate_demand_forecast_data(),
        "capacity_gantt": generate_capacity_gantt_data(),
        "disruption_management": generate_disruption_management_data(),
        "capacity_planning": generate_capacity_planning_data(),
    }

def generate_ai_analysis_data():
    """
    Generates synthetic data for the AI Analysis Panel.
    """
    trends = ["Upward", "Downward", "Stable"]
    anomalies = ["High demand spike", "Supply chain delay", "Unexpected machine downtime"]
    predictions = ["Increased demand next quarter", "Potential for stockout", "Opportunity for cost savings"]
    return {
        "trends": random.choice(trends),
        "anomalies": random.choice(anomalies),
        "predictions": random.choice(predictions),
    }

def generate_workforce_heatmap_data():
    """
    Generates synthetic workforce heatmap data for US states.
    """
    states = ["CA", "TX", "FL", "NY", "PA", "IL", "OH", "GA", "NC", "MI"]
    data = []
    for state in states:
        data.append({
            "state": state,
            "workforce_count": random.randint(100, 1000),
        })
    return data

def generate_demand_forecast_data():
    """
    Generates synthetic demand forecast data for the next 7 days.
    """
    data = []
    today = datetime.now()
    for i in range(7):
        date = today + timedelta(days=i)
        data.append({
            "date": date.strftime("%Y-%m-%d"),
            "demand": random.randint(500, 2000),
        })
    return data

def generate_capacity_gantt_data():
    """
    Generates synthetic data for the Capacity Gantt Chart.
    """
    tasks = ["Server Maintenance", "Software Upgrade", "New Feature Rollout", "Data Migration"]
    data = []
    today = datetime.now()
    for i in range(len(tasks)):
        start_date = today + timedelta(days=random.randint(0, 10))
        end_date = start_date + timedelta(days=random.randint(2, 7))
        data.append({
            "id": f"task_{i+1}",
            "name": tasks[i],
            "start": start_date.strftime("%Y-%m-%d"),
            "end": end_date.strftime("%Y-%m-%d"),
            "progress": random.randint(0, 100),
        })
    return data

def generate_disruption_management_data():
    """
    Generates synthetic data for the Disruption Management feature.
    """
    disruptions = ["Hurricane", "Tornado", "Wildfire", "Flood", "Power Outage"]
    locations = ["Florida", "Texas", "California", "Louisiana", "New York"]
    return {
        "disruption": random.choice(disruptions),
        "location": random.choice(locations),
        "mitigation": "Reroute supply chain, allocate emergency resources.",
    }

def generate_capacity_planning_data():
    """
    Generates synthetic data for the Capacity Planning feature.
    """
    return {
        "current_capacity": random.randint(5000, 10000),
        "simulated_capacity": random.randint(7000, 12000),
        "recommendation": "Increase staffing in the West region to meet projected demand.",
    }
