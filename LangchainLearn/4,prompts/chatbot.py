from langchain_groq.chat_models import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
load_dotenv()

model_llm=ChatGroq(model="qwen/qwen3-32b")
chat_history=[
  SystemMessage(content='you are a helpful AI assistant')
]

while True:
  user_input=input("you:")
  chat_history.append(HumanMessage(content=user_input))
  if user_input == 'exit':
    break
  result=model_llm.invoke(chat_history)
  chat_history.append(AIMessage(content=result.content))
  print("AI: ",result.content)
print(chat_history)