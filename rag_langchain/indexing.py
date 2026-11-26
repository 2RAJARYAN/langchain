from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from filereader import read_multiple_pdfs

embeddings=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectore_store = InMemoryVectorStore(embeddings)

DOC_PATH = [
    r"C:\Users\Raj Aryan\Documents\amdpro\Langchain_project\rag_langchain\pdfs\climate_change.pdf",
    r"C:\Users\Raj Aryan\Documents\amdpro\Langchain_project\rag_langchain\pdfs\global_warming.pdf"
]

docs=read_multiple_pdfs(DOC_PATH)

text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
all_splits=text_splitter.split_documents(docs)

print(f"split dpcumentation into {len(all_splits)} chunks")

vectore_store.add_documents(documents=all_splits)

print(f"indexed {len(all_splits)} chunks")
