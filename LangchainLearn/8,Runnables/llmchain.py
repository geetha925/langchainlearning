from langchain.llms import groq
from llmchain.chains import LLMchain
from langchain.prompts import prompTemplate

#load the llm 

#create a prompt template
prompt =prompTemplate(
  input_variable=['topic'],#defines what input is needed
  template="suggest a catchy blod title about{topic}"

)

#create an LLMChain
chain=LLMchain(llm=llm,prompTemplate)

#Run the chain with a specific topic
topic=input("Enter a topic")
output=chain.run(topic)

print("Generate Blog title:",output)