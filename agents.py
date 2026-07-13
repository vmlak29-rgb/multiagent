from llm import ask_llm
from tools import format_plan
def knowledge_agent(user_input):
    prompt = f"Explain clearly in simple terms: {user_input}"
    return ask_llm(prompt)
def planner_agent(user_input):
    prompt = f"Create a structured study plan for: {user_input}"
    return ask_llm(prompt)
def task_agent(user_input):
    prompt = f"Break this task into steps: {user_input}"
    return ask_llm(prompt)
def clarifier_agent(user_input):
    prompt = f"""
User said: {user_input}

Ask 2–3 follow-up questions to understand better.
"""
    return ask_llm(prompt)