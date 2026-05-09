import sys
import io
from src.core.state import AgentState

def reviewer_agent(state: AgentState) -> dict:
    """Агент-Критик: выполняет код в песочнице и перехватывает ошибки."""
    code_to_run = state["current_code"]
    print(f"\n[Сгенерированный код]:\n{code_to_run}\n")

    old_stdout = sys.stdout
    redirected_output = io.StringIO()
    sys.stdout = redirected_output
    error_msg = ""

    try:
        exec(code_to_run, {})
        result = redirected_output.getvalue()

        if result.strip() == "":
            error_msg = "AssertionError: Код выполнился, но ничего не вывел. Ты забыл вызвать функцию или использовать print()."

    except Exception as e:
        error_msg = f"{type(e).__name__}: {str(e)}"
        result = ""
    finally:
        sys.stdout = old_stdout

    print(f"\n--- [Агент-Критик] Итерация {state['iterations']} ---")
    if error_msg:
        print(f"❌ Найдена ошибка: {error_msg}")
    else:
        print(f"✅ Код выполнен успешно. Вывод: {result.strip()}")

    return {"execution_error": error_msg}