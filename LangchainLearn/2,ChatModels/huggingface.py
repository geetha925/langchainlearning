from langchain_huggingface import ChatHuggingFace ,HuggingFacepipeline

llm=HuggingFacepipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
   
)
model=ChatHuggingFace(llm=llm)
result=model.invoke("capital of india?")
print(result.content)