from langchain_ollama import OllamaLLM
model=OllamaLLM(model="llama3.2")
result=model.invoke(input="What is LLM")
print(result)