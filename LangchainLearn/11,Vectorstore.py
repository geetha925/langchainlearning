#pip install langchain chromadb openai tiktoken pypdf langchain_openai langachain_community
from langchain_openai import OpenAIEmbeddings
from langchain.vectorstores import chroma 
from langchain.schema import Document

#creating langchain documents for ipl player 
doc1=Document(
  page_content="hardik is one of most successful all rounder and playing for mi",
  metadata={"team":"Mumbai indains"}
)

doc2=Document(
  page_content="Virat kohli is captain of rcb and top order batsman",
  metadata={"team":"Royal challengers bangalore"}
)

doc3=Document(
  page_content="Rohit is one of the greatest palyer",
  metadata={"team":"Mumbai indains"}
)

doc4=Document(
  page_content="Dhoni is famous captin of csk and india ",
  metadata={"team":"Chennai super kings"}
)
doc5=Document(
  page_content="Jadeja is one of most successful all rounder and playing for csk",
  metadata={"team":"Chennai super kings"}
)

docs=[doc1,doc2,doc3,doc4,doc5]

vector_store=chroma(
  embedding_function=OpenAIEmbeddings(),
  presist_directory='chroma_db',
  collection_name='sample'
)

#add documents
vector_store.add_documents(docs)
#view documents 
vector_store.get(include=['embeddings','documents','metadatas'])
#search documents
vector_store.similarity_search(
  query='who among these are a bowler?',
  k=2 #how many similar object to get in results
)
#vector with similarity score 
vector_store.similarity_search_with_score(
  query='who among these are a bowler?',
  k=2
)

#meta data filtering
vector_store.similarity_search_with_score(
  query=""
  filter={"team":"chennai super kings"}
)

#update documents
updated_doc1=Document(
  page_content="Hardik is captain of mi",
  metadata={'team':'MI'}
)

vector_store.update_document(document_id="fffejejfjeij-dhd-refhj",document=updated_doc1)

#view documents 
vector_store.get(include=['embeddings','documents','metadatas'])

#delete documents 
vector_store.delete(ids=['09adshdsnfjkjf-dsadhjkd'])
