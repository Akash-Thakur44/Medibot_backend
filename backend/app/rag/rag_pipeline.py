from langchain_openai import ChatOpenAI
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from app.config import settings
from app.rag.retriever import get_retriever
from app.rag.prompts import SYSTEM_PROMPT



def run_rag(query: str):
    retriever = get_retriever()

    llm = ChatOpenAI(
        model="openai/gpt-oss-20b:free",
        api_key=settings.OPENAI_API_KEY,
        base_url=settings.OPENAI_BASE_URL
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "{input}")
    ])

    qa_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, qa_chain)

    response = rag_chain.invoke({"input": query})

    return {
        "answer": response["answer"],
        "sources": [doc.metadata for doc in response["context"]]
    }
