# rag.py

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def initialize_rag(pdf_path):
    """
    Loads PDF, splits text, creates embeddings,
    stores vectors in FAISS, and returns a retriever.
    """

    # Step 1: Load PDF
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    # Step 2: Split Text
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)

    # Step 3: Create Embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Step 4: Create Vector Database
    db = FAISS.from_documents(chunks, embeddings)

    # Step 5: Create Retriever
    retriever = db.as_retriever(search_kwargs={"k": 2})

    return retriever


def search_pdf(query, retriever):
    """
    Searches the PDF for relevant content.
    """

    docs = retriever.invoke(query)

    return "\n\n".join(
        [doc.page_content for doc in docs]
    )