from autogen import AssistantAgent, UserProxyAgent
from dotenv import load_dotenv
import os

load_dotenv()
# -----------------------------
# TOOL: Simulated Energy Sensor
# -----------------------------

def get_energy_usage():
    """
    Simulates live energy usage data from campus sensors.
    """
    return {
        "building": "Engineering Block",
        "peak_hour_usage_kwh": 520,
        "off_peak_usage_kwh": 310,
        "night_idle_waste_kwh": 120
    }

# -----------------------------
# LLM Configuration
# -----------------------------

llm_config = {
    "config_list": [
        {
            "model": "llama-3.1-8b-instant",
            "api_key": os.getenv("GROQ_API_KEY"),
            "base_url": "https://api.groq.com/openai/v1",
            "api_type": "openai"
        }
    ],
    "temperature": 0.3
}

# -----------------------------
# AGENTS
# -----------------------------

# Agent 1: Energy Monitor
energy_monitor = AssistantAgent(
    name="EnergyMonitor",
    system_message=(
        "You are an Energy Monitoring Agent. "
        "You are responsible for collecting and reporting campus energy usage data."
    ),
    llm_config=llm_config,
)

# Agent 2: Energy Analyst
energy_analyst = AssistantAgent(
    name="EnergyAnalyst",
    system_message=(
        "You analyze energy usage data, detect inefficiencies, "
        "and summarize key findings."
    ),
    llm_config=llm_config,
)

# Agent 3: Recommendation Agent
recommendation_agent = AssistantAgent(
    name="RecommendationAgent",
    system_message=(
        "You generate clear and actionable energy-saving recommendations "
        "based on the analysis provided."
    ),
    llm_config=llm_config,
)

# -----------------------------
# USER PROXY (Orchestrator)
# -----------------------------

user = UserProxyAgent(
    name="User",
    human_input_mode="NEVER",
    code_execution_config=False
)

# -----------------------------
# SEQUENTIAL PIPELINE
# -----------------------------

print("\n--- SMART CAMPUS ENERGY ADVISOR RUN STARTED ---\n")

# STEP 1: Tool usage (function call)
energy_data = get_energy_usage()

user.initiate_chat(
    energy_monitor,
    message=f"Here is the latest energy usage data collected from sensors:\n{energy_data}"
)

# STEP 2: Analysis
energy_monitor.send(
    energy_analyst,
    message=f"Analyze the following energy data and identify inefficiencies:\n{energy_data}"
)

# STEP 3: Recommendations
energy_analyst.send(
    recommendation_agent,
    message="Based on the analysis, generate energy optimization recommendations."
)

print("\n--- RUN COMPLETED SUCCESSFULLY ---\n")
