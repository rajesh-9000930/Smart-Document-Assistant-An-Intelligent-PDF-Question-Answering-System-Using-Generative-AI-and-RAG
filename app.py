import os
import streamlit as st
from dotenv import load_dotenv

from rag_engine import build_vector_store, answer_question

load_dotenv()

st.set_page_config(
    page_title="Smart Document Assistant",
    page_icon="📚",
    layout="wide",
)

st.title("📚 Smart Document Assistant")
st.caption("Ask questions about your PDF documents using Retrieval-Augmented Generation (RAG).")

with st.sidebar:
    st.header("1. Upload documents")
    uploads = st.file_uploader(
        "Choose one or more PDF files",
        type=["pdf"],
        accept_multiple_files=True,
        help="Text-based PDFs are supported. Scanned image-only PDFs need OCR first.",
    )

    st.header("2. Build your knowledge base")
    chunk_size = st.slider("Chunk size", min_value=300, max_value=1500, value=800, step=100)
    chunk_overlap = st.slider("Chunk overlap", min_value=0, max_value=300, value=120, step=20)
    top_k = st.slider("Retrieved passages", min_value=1, max_value=8, value=4)

    process_clicked = st.button("Process PDFs", type="primary", use_container_width=True)
    clear_clicked = st.button("Clear knowledge base and chat", use_container_width=True)

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "processed_files" not in st.session_state:
    st.session_state.processed_files = []
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if clear_clicked:
    st.session_state.vector_store = None
    st.session_state.processed_files = []
    st.session_state.chat_history = []
    st.rerun()

if process_clicked:
    if not uploads:
        st.sidebar.warning("Upload at least one PDF first.")
    else:
        try:
            with st.spinner("Reading PDFs, splitting text, creating embeddings, and indexing..."):
                vector_store, file_names, chunk_count = build_vector_store(
                    uploads,
                    chunk_size=chunk_size,
                    chunk_overlap=chunk_overlap,
                )
            st.session_state.vector_store = vector_store
            st.session_state.processed_files = file_names
            st.session_state.chat_history = []
            st.sidebar.success(
                f"Knowledge base ready: {len(file_names)} PDF(s), {chunk_count} text chunks."
            )
        except Exception as exc:
            st.sidebar.error(f"Could not process the PDFs: {exc}")

if st.session_state.vector_store is None:
    st.info("Upload PDF files in the sidebar, then select **Process PDFs**.")
    st.markdown(
        """
        **What this app does**
        1. Extracts text from PDFs.
        2. Splits text into smaller passages.
        3. Converts passages into embeddings.
        4. Stores embeddings in a FAISS vector index.
        5. Retrieves relevant passages for your question.
        6. Uses an LLM to answer from the retrieved context.
        """
    )
else:
    st.success(
        "Knowledge base is ready: " + ", ".join(st.session_state.processed_files)
    )

    for item in st.session_state.chat_history:
        with st.chat_message("user"):
            st.write(item["question"])
        with st.chat_message("assistant"):
            st.markdown(item["answer"])
            with st.expander("Retrieved source passages"):
                for source in item["sources"]:
                    st.markdown(
                        f"**{source['source']} — page {source['page']}**"
                    )
                    st.write(source["text"])

    question = st.chat_input("Ask a question about your uploaded PDFs...")
    if question:
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):
            try:
                with st.spinner("Searching your PDFs and preparing an answer..."):
                    answer, sources = answer_question(
                        question=question,
                        vector_store=st.session_state.vector_store,
                        top_k=top_k,
                    )
                st.markdown(answer)
                with st.expander("Retrieved source passages"):
                    if not sources:
                        st.write("No source passages were retrieved.")
                    for source in sources:
                        st.markdown(
                            f"**{source['source']} — page {source['page']}**"
                        )
                        st.write(source["text"])

                st.session_state.chat_history.append(
                    {
                        "question": question,
                        "answer": answer,
                        "sources": sources,
                    }
                )
            except Exception as exc:
                st.error(f"Could not answer the question: {exc}")

st.divider()
st.caption(
    "Note: Answers are generated from retrieved PDF passages and may still contain errors. "
    "Check the cited source passages before relying on an answer."
)
