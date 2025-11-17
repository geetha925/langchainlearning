from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import gorqEmbeddings
from langchain.vectorstores import FAISS
from langchain.llms import gorq

#load the document
loader = TextLoader("doc.txt") #ensure docs.txt exists
documents=loader.load()

#split the text into smaller chunks 
text_splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
docs=text_splitter.split_documents(documents)

#convert text into embeddings & store in FAISS
vectorstore=FAISS.from_documents(docs,gorqEmbeddings())

#create a retriever(fetches relevant documents)
retriever=vectorstore.as_retriever()

#Manually retrieve relevant documents
query="what are the key takeways from the document?"
retrieved_docs=retriever.get_relevant_documents(query)

#combine retrived text into a single prompt
retrieved_text="\n".join([doc.page_content for doc in retrieved_docs])

#initialize the llm
llm=openAI(modeljjw temperature=0.7)

#manually pass retrived text to llm
prompt=f"Based on the following text ,answer the question:{query}\n\n {retrieved_text}"
answer=llm.predict(prompt)

#print the answer
print("Answer:",answer)