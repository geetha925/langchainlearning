from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv  
load_dotenv()
model = ChatAnthropic(model="gpt-3.5-turbo-instruct")
result=model.invoke("What is the capital of india?")
print(result.content)