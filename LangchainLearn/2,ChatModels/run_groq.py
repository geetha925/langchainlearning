from langchain_groq.chat_models import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model_llm=ChatGroq(
  model="qwen/qwen3-32b"
)
result=model_llm.invoke("Capital of india ?")
print(result.content)