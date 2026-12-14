# 📚 Smart Document Assistant: An Intelligent PDF Question-Answering System Using Generative AI and Retrieval-Augmented Generation (RAG)

## 🚀 Project Overview

Smart Document Assistant is an intelligent document question-answering application developed using **Python, Generative AI, LangChain, and Retrieval-Augmented Generation (RAG)**.

The application allows users to upload PDF documents and ask questions based on their content. Instead of manually searching through lengthy documents, users can interact with an AI-powered chatbot to retrieve relevant information and receive context-aware answers.

The system uses **Hugging Face Sentence Transformers** to generate text embeddings, **FAISS** for vector similarity search, and an **OpenAI Large Language Model (LLM)** to generate answers based on the retrieved document content.

The application provides an interactive interface using Streamlit and displays relevant source documents and page numbers to help users verify the generated answers.

---

## 🎯 Project Objectives

- Develop an intelligent PDF question-answering application using Generative AI.
- Implement Retrieval-Augmented Generation (RAG) for document-based question answering.
- Extract and process text from uploaded PDF documents.
- Generate semantic embeddings using Hugging Face.
- Store and retrieve document embeddings using FAISS.
- Integrate LangChain with an LLM for context-aware response generation.
- Provide an interactive chatbot interface for document interaction.

---

## ✨ Key Features

- **PDF Upload:** Upload one or multiple PDF documents.
- **Text Extraction:** Extract text from PDF documents using PyPDF.
- **Text Chunking:** Divide extracted content into smaller, manageable text chunks.
- **Embedding Generation:** Convert text chunks into numerical vector representations using Hugging Face.
- **Vector Search:** Store and search document embeddings using FAISS.
- **Semantic Retrieval:** Retrieve relevant passages based on user questions.
- **AI-Powered Responses:** Generate answers using an OpenAI LLM.
- **Source References:** Display source PDF names and page numbers for retrieved passages.
- **Interactive Chatbot:** Ask questions and receive responses through a Streamlit interface.
- **Context-Based Answers:** Instruct the LLM to answer using retrieved document content and acknowledge when the documents do not contain enough information.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Building LLM and RAG workflows |
| Generative AI | Intelligent answer generation |
| OpenAI API | Large Language Model integration |
| Hugging Face | Text embedding generation |
| Sentence Transformers | Semantic text representation |
| FAISS | Vector storage and similarity search |
| PyPDF | PDF text extraction |
| Streamlit | Interactive web application |
| Git and GitHub | Version control and project hosting |

---

## 🏗️ System Architecture

The application follows a Retrieval-Augmented Generation architecture.

```text
             USER
               |
               v
       Upload PDF Documents
               |
               v
        PDF Text Extraction
             (PyPDF)
               |
               v
         Text Chunking
      (LangChain Splitter)
               |
               v
       Embedding Generation
       (Hugging Face Model)
               |
               v
       FAISS Vector Index
               |
               |
       USER ASKS QUESTION
               |
               v
        Similarity Search
               |
               v
       Retrieve Relevant
          Text Chunks
               |
               v
       LangChain Prompt
               |
               v
         OpenAI LLM
               |
               v
       Context-Aware Answer
               |
               v
       Display Answer and
         Source Passages
```

---

## ⚙️ How the Project Works

### 1. Document Upload

Users upload one or multiple PDF documents through the Streamlit application.

### 2. Text Extraction

The PyPDF library extracts text from each PDF page while preserving document names and page information.

### 3. Text Chunking

The extracted content is divided into smaller chunks using LangChain's `RecursiveCharacterTextSplitter`.

This helps the retrieval system identify relevant information more effectively.

### 4. Embedding Generation

The Hugging Face Sentence Transformer model converts text chunks into numerical embeddings.

Model used:

`sentence-transformers/all-MiniLM-L6-v2`

### 5. Vector Storage

The generated embeddings are stored in a FAISS vector index.

FAISS enables similarity-based searching to identify document passages related to user questions.

### 6. Information Retrieval

When users submit a question, the application searches the FAISS index and retrieves the most relevant text chunks.

### 7. Response Generation

LangChain combines the retrieved document context with the user's question and sends it to the OpenAI LLM.

The LLM generates a response based on the supplied document context.

### 8. Answer Display

The application displays the generated response along with retrieved source passages, including PDF filenames and page numbers.

---

## 📁 Project Structure

```text
Smart-Document-Assistant-GenAI-RAG/
│
├── app.py
│
├── rag_engine.py
│
├── requirements.txt
│
├── .env.example
│
├── .gitignore
│
├── README.md
│
└── .streamlit/
    └── config.toml
```

### File Description

| File | Description |
|---|---|
| `app.py` | Streamlit frontend and application workflow |
| `rag_engine.py` | PDF processing, chunking, embedding, retrieval and LLM integration |
| `requirements.txt` | Required Python packages |
| `.env.example` | Example environment configuration |
| `.gitignore` | Excludes sensitive and unnecessary files |
| `README.md` | Project documentation |
| `.streamlit/config.toml` | Streamlit application configuration |

---

## 💻 Installation and Setup

Follow these steps to run the project on your local machine.

### Prerequisites

- Python 3.10, 3.11 or 3.12
- Visual Studio Code
- Git
- Internet connection
- OpenAI API key with API access and available quota

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Smart-Document-Assistant-GenAI-RAG.git
```

Navigate to the project directory:

```bash
cd Smart-Document-Assistant-GenAI-RAG
```

### Step 2: Create a Virtual Environment

For Windows:

```powershell
py -3.12 -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### Step 4: Configure the API Key

Create a `.env` file in the project root directory.

Copy the configuration from `.env.example`:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

Replace the placeholder with your valid OpenAI API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### Step 5: Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

---

## 🧪 Example Usage

1. Open the Smart Document Assistant application.
2. Upload a PDF containing Machine Learning, Deep Learning, Python, or other study material.
3. Click the **Process PDFs** button.
4. Wait for document extraction, embedding generation, and FAISS indexing.
5
