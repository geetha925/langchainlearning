from langchain_groq.chat_models import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel ,RunnableLambda,RunnablePassthrough

load_dotenv()
def word_counter(text):
  return len(text.split())

prompt=PromptTemplate(
  template="write a joke about {topic}",
  input_variables=['topic']
)

model_llm=ChatGroq( model="qwen/qwen3-32b")

parser=StrOutputParser()

joke_gen_chain=RunnableSequence(prompt,model_llm,parser)

parallel_chain=RunnableParallel({
  'joke':RunnablePassthrough(),
  'word_count':RunnableLambda(word_counter)
  #'word_count':RunnableLambda(lambda x:len(x.split()))
})

final_chain=RunnableSequence(joke_gen_chain ,parallel_chain)

print(final_chain.invoke({'topic':'AI'}))

#result=final_chain.invoke({'topic':'AI'})
#final_result="""{} \n word count - {}""".format(result['joke'],result['word_count'])


















runnable_word_counter=RunnableLambda(word_counter)
print(runnable_word_counter.invoke('Hi there how are you?'))