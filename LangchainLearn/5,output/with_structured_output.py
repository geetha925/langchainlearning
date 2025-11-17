from langchain_groq.chat_models import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional  
load_dotenv()

model_llm=ChatGroq(model="openai/gpt-oss-120b")

#schema
class Review(TypedDict):
  key_themes:Annotated[list[str],"Write down all the key themes discussed in the review in a list"]
  summary:Annotated[str,"A breif summary of the review"]
  sentiment:Annotated[str,"Return sentiment of the review either negative,positive or neutral"] 
  pros:Annotated[Optional[list[str]],"Write down all the pros inside a list"]
  cons:Annotated[Optional[list[str]],"Write down all the cons inside a list"]
structured_model=model_llm.with_structured_output(Review)
result=model_llm.invoke("""The hardware is great, but the software feels bloated. There are too many
pre-installed apps that I can't remove.Also, the UI looks outdated compared to other brands.Hoping for the software update to fix this.""")

print(result)
print(result.content["summary"])
print(result.content ["sentiment"])