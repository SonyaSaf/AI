import json
from src.workflows.verification import build_workflow

if __name__ == "__main__":
    # Загружаем задачу из нашего мини-датасета
    with open("data/school_tasks.json", "r", encoding="utf-8") as f:
        tasks = json.load(f)

    school_task = tasks["task_1"]

    print("Начинаем работу цифровой лаборатории...")
    initial_state = {
        "task": school_task,
        "messages": [],
        "iterations": 0
    }

    # Собираем граф
    app = build_workflow()

    # Запускаем процесс
    for output in app.stream(initial_state):
        for key, value in output.items():
            print(f"[*] Отработал узел: {key}")

    print("\nПроцесс завершен.")