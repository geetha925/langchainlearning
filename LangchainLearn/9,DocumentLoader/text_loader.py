from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq.chat_models import ChatGroq
from dotenv import load_dotenv
load_dotenv()

model_llm=ChatGroq(
  model="qwen/qwen3-32b"
)

prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

loader=TextLoader('./DocumentLoader/cricket.txt')

docs=loader.load()

print(docs)
print(type(docs))
print(type(docs[0].page_content))
print(len(docs))
print(type(docs[0].metadata))

chain = prompt | model_llm | parser

print(chain.invoke({'poem':docs[0].page_content}))
