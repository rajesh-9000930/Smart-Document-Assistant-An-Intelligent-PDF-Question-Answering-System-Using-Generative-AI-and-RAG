import os
from io import BytesIO
from typing import List, Tuple

from dotenv import load_dotenv
from pypdf import PdfReader

from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI

load_dotenv()

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2",
)
DEFAULT_CHAT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def _extract_pdf_documents(uploaded_files) -> List[Document]:
    """Extract text from each uploaded PDF and retain file/page metadata."""
    documents = []

    for uploaded_file in uploaded_files:
        try:
            reader = PdfReader(BytesIO(uploaded_file.getvalue()))
        except Exception as exc:
            raise ValueError(
                f"Could not read '{uploaded_file.name}'. Make sure it is a valid PDF."
            ) from exc

        if reader.is_encrypted:
            raise ValueError(
                f"'{uploaded_file.name}' is password-protected. Upload an unlocked PDF."
            )

        for page_number, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if text:
                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": uploaded_file.name,
                            "page": page_number,
                        },
                    )
                )

    if not documents:
        raise ValueError(
            "No selectable text was found in the uploaded PDFs. "
            "If they are scanned documents, run OCR first and upload searchable PDFs."
        )

    return documents


def _get_embeddings():
    """Load the sentence-transformer embedding model."""
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


def build_vector_store(
    uploaded_files,
    chunk_size: int = 800,
    chunk_overlap: int = 120,
) -> Tuple[FAISS, list, int]:
    """Create a FAISS index from the uploaded PDF text."""
    if chunk_overlap >= chunk_size:
        raise ValueError("Chunk overlap must be smaller than chunk size.")

    pages = _extract_pdf_documents(uploaded_files)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_documents(pages)

    if not chunks:
        raise ValueError("The PDFs did not contain enough text to create chunks.")

    embeddings = _get_embeddings()
    vector_store = FAISS.from_documents(chunks, embeddings)

    file_names = list(dict.fromkeys(
        doc.metadata["source"] for doc in pages
    ))
    return vector_store, file_names, len(chunks)


def answer_question(
    question: str,
    vector_store: FAISS,
    top_k: int = 4,
):
    """Retrieve relevant chunks and ask the configured LLM to answer."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is missing. Add it to your .env file and restart Streamlit."
        )

    model_name = os.getenv("OPENAI_MODEL", DEFAULT_CHAT_MODEL)
    llm = ChatOpenAI(
        model=model_name,
        temperature=0,
        api_key=api_key,
    )

    retrieved_docs = vector_store.similarity_search(question, k=top_k)
    if not retrieved_docs:
        return "I could not find relevant information in the uploaded documents.", []

    context_blocks = []
    sources = []

    for doc in retrieved_docs:
        source_name = doc.metadata.get("source", "Unknown file")
        page_number = doc.metadata.get("page", "Unknown")
        context_blocks.append(
            f"[Source: {source_name}, page: {page_number}]\n{doc.page_content}"
        )
        sources.append(
            {
                "source": source_name,
                "page": page_number,
                "text": doc.page_content,
            }
        )

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
You are a careful assistant that answers questions about uploaded documents.

Rules:
- Use only the information in the supplied context.
- If the context does not contain the answer, say that the uploaded documents
  do not provide enough information.
- Do not invent facts or pretend to have read material that is not in the context.
- Give a clear, concise answer.
- When useful, mention the source file and page shown in the context.

Context:
{context}
""".strip(),
            ),
            ("human", "{question}"),
        ]
    )

    chain = prompt | llm
    response = chain.invoke(
        {
            "context": "\n\n---\n\n".join(context_blocks),
            "question": question,
        }
    )

    return response.content, sources
