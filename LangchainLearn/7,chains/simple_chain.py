from langchain_groq.chat_models import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
prompt = PromptTemplate(
    template='Generate 5 interesting facts about {topic}',
    input_variables=['topic']
)

model_llm=ChatGroq(model="qwen/qwen3-32b")

parser = StrOutputParser()

chain = prompt | model_llm | parser

result = chain.invoke({'topic':'Music'})

print(result)
#for visual the chain steps 
chain.get_graph().print_ascii()