from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_groq.chat_models import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model_llm=ChatGroq(model="qwen/qwen3-32b")
messages=[
  SystemMessage(content="You are a helful assistant"),
  HumanMessage(content="Tell me about Langchain")
]
result=model_llm.invoke(messages)
messages.append(AIMessage(content=result.content))

print(messages)