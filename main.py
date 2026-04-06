import os
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

_SCR_PATH = os.path.dirname(os.path.abspath(__file__))
persist_dir = os.path.join(_SCR_PATH, "data", "vector_store")

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def pdf_bot():
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    vector_store = Chroma(
        persist_directory=persist_dir,
        embedding_function=embeddings
    )
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    llm = ChatOllama(model="phi3", temperature=0.1)

    template = """You are an PERSONAL PDF CHATBOT. 
    Use the following context to answer the question. 
    If the answer isn't in the context, say you don't know.
    
    Context: {context}
    
    Question: {question}
    
    Answer:"""
    
    prompt = ChatPromptTemplate.from_template(template)

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return rag_chain

if __name__ == "__main__":
    print("--- 🌾 Personal Chat Bot Active ---")
    bot = pdf_bot()
    
    while True:
        user_input = input("\nQuery: ")
        if user_input.lower() in ['exit', 'quit']:
            break
        
        response = bot.invoke(user_input)
        print(f"\nAI Expert: {response}")