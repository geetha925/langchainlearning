from langchain_groq.chat_models import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel 

load_dotenv()
prompt1=PromptTemplate(
  template="Generate a tweet about {topic}",
  input_variables=['topic']
)

prompt2=PromptTemplate(
  template="Generate a linkedin post about {topic}",
  input_variables=['topic']
)

model_llm=ChatGroq( model="qwen/qwen3-32b")

parser=StrOutputParser()

parallel_chain=RunnableParallel({
  'tweet':RunnableSequence(prompt1,model_llm,parser),
  'linkedin':RunnableSequence(prompt2,model_llm,parser)
})

result=parallel_chain.invoke({'topic':"AI"})
print(result['tweet'])
print(result['linkedin'])