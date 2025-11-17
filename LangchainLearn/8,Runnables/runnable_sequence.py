from langchain_groq.chat_models import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel ,RunnablePassthrough

load_dotenv()

prompt1=PromptTemplate(
  template="write a joke about {topic}",
  input_variables=['topic']
)

model_llm=ChatGroq( model="qwen/qwen3-32b")

parser=StrOutputParser()

prompt2=PromptTemplate(
  template='Explain the following joke-{text}',
  input_variables=['text']
)

joke_gen_chain = prompt1 | model_llm | parser 

parallel_chain=RunnableParallel({
  'joke':RunnablePassthrough(),
   'explanation': prompt2 | model_llm | parser
})

final_chain = joke_gen_chain | parallel_chain  

print(final_chain.invoke({'topic':'Marriage'}))
