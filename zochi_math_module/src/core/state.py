import operator
from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    task: str           # Исходная задача из школьной программы
    math_logic: str     # Формализованные формулы
    current_code: str   # Сгенерированный Python-код
    execution_error: str# Текст ошибки (если есть)
    iterations: int     # Счетчик циклов верификации