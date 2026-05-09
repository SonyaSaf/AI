from langchain_core.messages import HumanMessage
from src.core.state import AgentState
from src.core.llm import llm

def math_agent(state: AgentState) -> dict:
    """Агент-Теоретик: извлекает математические формулы из условия."""
    prompt = f"""Ты учитель математики. Твоя задача — формализовать школьную задачу.
    Задача: {state['task']}
    Выведи только необходимые формулы и пошаговую математическую логику решения. Без лишних слов."""

    response = llm.invoke([HumanMessage(content=prompt)])
    return {"math_logic": response.content}