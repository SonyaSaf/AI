import re
from langchain_core.messages import HumanMessage
from src.core.state import AgentState
from src.core.llm import llm


def extract_python_code(text: str) -> str:
    """Вспомогательная функция: вырезает чистый код из ответа модели."""
    # Ищем текст между ```python и ``` или просто ``` и ```
    match = re.search(r'```(?:python)?(.*?)```', text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()

    # Если кавычек нет, но есть лишний текст, пытаемся почистить (удалить "Вот код:")
    cleaned = text.replace("Вот код:", "").replace("Вот исправленный код:", "").strip()
    return cleaned


def coder_agent(state: AgentState) -> dict:
    """Агент-Программист: пишет код на основе математической логики."""
    error_context = ""
    if state.get("execution_error"):
        error_context = (
            f"\nВНИМАНИЕ! Прошлый код выдал ошибку:\n{state['execution_error']}\n"
            f"Не меняй саму математическую формулу! Ошибка означает, что нарушена Область Допустимых Значений (ОДЗ) "
            f"или базовые математические законы (деление на ноль, корень из отрицательного числа, несуществующая фигура). "
            f"Добавь проверку условий через if/else перед вычислениями (например, проверь неравенство треугольника), "
            f"чтобы код не падал, а выводил текст об ошибке данных."
        )

    prompt = f"""Ты Python-программист. Напиши код для решения задачи.
    Логика решения: {state['math_logic']}
    {error_context}

    ВАЖНО: Верни ТОЛЬКО чистый Python-код. Без markdown-разметки. Без слов "Вот код". 
    Код должен выводить ответ в консоль с помощью print()."""

    response = llm.invoke([HumanMessage(content=prompt)])

    # Очищаем ответ модели от болтовни и разметки
    raw_response = response.content
    clean_code = extract_python_code(raw_response)

    current_iters = state.get("iterations", 0)
    return {"current_code": clean_code, "iterations": current_iters + 1}