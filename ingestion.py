from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma  
import os

_SCR_PATH = os.path.dirname(os.path.abspath(__file__))

def data_ingestion():

    DATA_PATH = os.path.join(_SCR_PATH, "data","raw_pdf")

    print(f"Starting data loading from {DATA_PATH}")

    loader = DirectoryLoader(
        path=DATA_PATH,
        glob="*.pdf",
        loader_cls=PyPDFLoader
    )
    
    documents = loader.load()
    print(f"Documents loaded successfully. Total pages: {len(documents)}")

    print(f"Initializing Chunking...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,  
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    print(f"Document chunking done! Total chunks: {len(chunks)}")
    print(f"Initializing Vector Embeddings...")

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    print(f"Initializing vector store...")
    persist_dir = os.path.join(_SCR_PATH, "data", "vector_store")
    
    os.makedirs(persist_dir, exist_ok=True)

    vector_store = Chroma.from_documents(
        documents=chunks, 
        embedding=embeddings,
        persist_directory=persist_dir
    )
    
    print(f"Vector Database created at: {persist_dir}")
    return vector_store

if __name__ == "__main__":
    data_ingestion()