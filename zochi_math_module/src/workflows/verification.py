from langgraph.graph import StateGraph, END
from src.core.state import AgentState
from src.agents.math_agent import math_agent
from src.agents.coder_agent import coder_agent
from src.agents.reviewer_agent import reviewer_agent

def route_after_execution(state: AgentState) -> str:
    """Логика перехода: вернуть программисту или завершить."""
    if not state.get("execution_error"):
        return "success"

    if state.get("iterations", 0) >= 3:
        print("\n⚠️ Достигнут лимит итераций. Принудительное завершение.")
        return "max_iterations"

    return "retry"

def build_workflow():
    """Функция сборки и компиляции графа."""
    workflow = StateGraph(AgentState)

    workflow.add_node("Math_Formalizer", math_agent)
    workflow.add_node("Code_Generator", coder_agent)
    workflow.add_node("Code_Reviewer", reviewer_agent)

    workflow.set_entry_point("Math_Formalizer")
    workflow.add_edge("Math_Formalizer", "Code_Generator")
    workflow.add_edge("Code_Generator", "Code_Reviewer")

    workflow.add_conditional_edges(
        "Code_Reviewer",
        route_after_execution,
        {
            "success": END,
            "max_iterations": END,
            "retry": "Code_Generator"
        }
    )

    return workflow.compile()