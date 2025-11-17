#llm load

#create a prompt template
prompt=promptTemplate(
  input_variables=["topic"],
  template="suggest a catchy blog title about {topic}."
)

#define the input
topic=input("enter a topic")
#format the prompt manually using promptTemplate
formatted_prompt=prompt.format(topic=topic)

#call the LLM directly
blog_title=llm.predict(formatted_prompt)

#prompt the output
print("Generate Blog Title:",blog_title)