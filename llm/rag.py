from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import FakeEmbeddings

def load_retriever():
    loader = TextLoader("data/knowledge_base.md")
    docs = loader.load()

    embeddings = FakeEmbeddings(size=384)

    vectorstore = FAISS.from_documents(
        docs,
        embeddings
    )

    return vectorstore.as_retriever()
