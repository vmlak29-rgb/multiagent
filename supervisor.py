from llm import ask_llm
from agents import knowledge_agent, planner_agent, task_agent, clarifier_agent
def supervisor(user_input):

    prompt = f"""
You are a supervisor AI.
Decide ONE or MULTIPLE:
- knowledge
- planner
- task
- clarifier
User input: {user_input}
Rules:
- If asking explanation → knowledge
- If asking study plan → planner
- If asking steps/task → task
- If unclear → clarifier
Reply only comma-separated words.
"""
    decision = ask_llm(prompt).lower()
    responses = []
    if "knowledge" in decision:
        responses.append(knowledge_agent(user_input))
    if "planner" in decision:
        responses.append(planner_agent(user_input))
    if "task" in decision:
        responses.append(task_agent(user_input))
    if "clarifier" in decision:
        responses.append(clarifier_agent(user_input))
    return responses