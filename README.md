# Smart Document Assistant — Generative AI with RAG

A beginner-friendly PDF question-answering application built with Python, Streamlit, LangChain, Hugging Face sentence embeddings, FAISS, and an OpenAI chat model.

## Features

- Upload one or more text-based PDF documents.
- Extract text while preserving the PDF filename and page number.
- Split extracted text into overlapping chunks.
- Create embeddings using `sentence-transformers/all-MiniLM-L6-v2`.
- Store and search embeddings with FAISS.
- Retrieve relevant passages for a user question.
- Generate a grounded answer with an OpenAI chat model.
- Display the source PDF and page number for retrieved passages.
- Clear the current knowledge base and chat.

## Project structure

```text
smart_document_assistant/
├── app.py
├── rag_engine.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── .streamlit/
    └── config.toml
```

## Requirements

- Windows, macOS, or Linux
- Python 3.10–3.12 recommended
- Internet access for installing packages and downloading the embedding model
- An OpenAI API key with API access and available billing/credits

The embedding model is downloaded and runs locally. The OpenAI chat model uses API calls, which may incur charges. ChatGPT subscriptions and API billing are separate.

## Setup on Windows (PowerShell)

1. Open this folder in VS Code.
2. Create a virtual environment:

   ```powershell
   py -3.12 -m venv .venv
   ```

3. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, you can use Command Prompt:

   ```cmd
   .venv\Scripts\activate.bat
   ```

4. Upgrade pip and install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Create your environment file:

   ```powershell
   Copy-Item .env.example .env
   ```

6. Open `.env` and replace the placeholder with your own API key:

   ```text
   OPENAI_API_KEY=your_real_key_here
   OPENAI_MODEL=gpt-4o-mini
   EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
   ```

   Never share your API key or commit `.env` to GitHub.

7. Start the app:

   ```powershell
   streamlit run app.py
   ```

8. In the browser, upload PDFs in the sidebar and click **Process PDFs**. Once processing completes, ask questions in the chat box.

## Setup on macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

Add your API key to `.env`, then run:

```bash
streamlit run app.py
```

## How the RAG pipeline works

1. **Load:** PyPDF extracts text from each PDF page.
2. **Split:** `RecursiveCharacterTextSplitter` creates smaller overlapping text chunks.
3. **Embed:** Hugging Face converts each chunk into a numerical vector.
4. **Index:** FAISS stores vectors for similarity search.
5. **Retrieve:** The app searches for the most relevant chunks for the question.
6. **Generate:** LangChain sends the question and retrieved context to the OpenAI chat model.
7. **Cite:** The UI shows the retrieved PDF filenames and page numbers.

## Try these questions

- Summarize the main topics in this document.
- Explain the concept introduced in the second chapter.
- What are the advantages and disadvantages mentioned in the PDF?
- List the steps described for the process.
- Which page discusses model evaluation?

Use questions whose answers are actually present in your uploaded PDFs.

## Important limitations

- This version supports PDFs with selectable text. Scanned image-only PDFs require OCR before upload.
- Answers depend on the quality and content of the uploaded documents and may be incorrect. Check the retrieved passages.
- The app currently keeps the FAISS index in Streamlit session state. It is not a permanent multi-user database.
- The app does not authenticate users. Do not upload confidential or sensitive documents.
- The OpenAI API sends the question and retrieved document passages to the configured provider. Review the provider's data policies before using private documents.
- A working OpenAI API key is required for answer generation.

## Common issues

### `OPENAI_API_KEY is missing`
Check that `.env` is in the same folder as `app.py`, that the variable is spelled correctly, and restart Streamlit.

### PDF contains no text
The PDF may be scanned. Use OCR to create a searchable PDF, then upload it again.

### Package installation fails
Use Python 3.10, 3.11, or 3.12 in a fresh virtual environment, upgrade pip, and retry installation.

### API authentication or quota error
Check that the API key is valid and that API billing/credits are available.

### App does not open
Make sure the terminal is in the project folder and run `streamlit run app.py`.

## Suggested future improvements

- OCR support for scanned PDFs.
- Persistent FAISS index and document management.
- Chat history export.
- Streaming LLM responses.
- User login and access control.
- Evaluation using a small question-and-answer test set.
- Add a second LLM provider or a locally hosted model.

## Resume description (use only after you have built and tested it)

**Smart Document Assistant — Generative AI and RAG Application**  
*Python, LangChain, Streamlit, Hugging Face, FAISS, OpenAI API*

- Built a PDF question-answering application using Retrieval-Augmented Generation (RAG).
- Implemented PDF text extraction, recursive chunking, and Hugging Face embeddings.
- Used FAISS similarity search to retrieve relevant passages from uploaded documents.
- Integrated an LLM through LangChain to generate context-grounded answers and show source pages.
