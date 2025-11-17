from langchain_groq.chat_models import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

model_llm=ChatGroq(model="qwen/qwen3-32b")

#detailed report prompt
template1 = PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)

# 2nd prompt -> summary
template2 = PromptTemplate(
    template='Write a 5 line summary on the following text. /n {text}',
    input_variables=['text']
)

prompt1 = template1.invoke({'topic':'black hole'})

result = model_llm.invoke(prompt1)

prompt2 = template2.invoke({'text':result.content})

result1 = model_llm.invoke(prompt2)

print(result1.content)
