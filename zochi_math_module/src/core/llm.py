from langchain_ollama import ChatOllama

# Инициализируем локальную модель
llm = ChatOllama(model="llama3", temperature=0)