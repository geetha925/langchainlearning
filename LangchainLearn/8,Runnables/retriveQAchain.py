from langchain.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq # For the LLM
from langchain_community.embeddings import GroqEmbeddings # Assuming Groq provides embeddings, though a community embedding model is often used
from langchain.chains import RetrievalQA # This import still works, but is considered 'Legacy'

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
#initialize the llm
llm=openAI(modeljjw temperature=0.7)

#create RetrivevalQAchain
qa_chain=RetrievalQA.from_chain_type(llm=llm,retriever=retriever)

#ask a question
query="what are the key takeways from the document?"
answer=qa_chain.run(query)
print("answer:",answer)