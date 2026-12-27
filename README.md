# 🚀 AI Career Intelligence – Multi-Document RAG Assistant

### An AI-Powered Multi-Document Question Answering System using Retrieval-Augmented Generation (RAG)

---

## 📌 1. Project Overview

AI Career Intelligence is an AI-powered Multi-Document Retrieval-Augmented Generation (RAG) application developed using Python and Streamlit.

The main purpose of this project is to help users extract meaningful information from multiple documents without manually reading each file.

Users can upload multiple documents in different formats, including PDF, DOCX, CSV, Excel, and TXT, and ask questions about their content through an interactive AI assistant.

The system uses semantic search to retrieve relevant information from uploaded documents and Google's Gemini model to generate meaningful, context-aware responses.

It also provides a RAG Trace feature that allows users to inspect retrieved document chunks and similarity scores, improving transparency and debugging.

**The application does not require a separate job description input. Users can directly ask questions about their uploaded career-related and reference documents.**

---

## 🎯 2. Why I Chose This Project

I chose this project because managing and searching information across multiple documents is a common real-world problem.

Students, job seekers, and professionals often have several documents containing career information, technical skills, interview questions, job-related information, and learning materials.

Manually searching through all these documents takes time and makes it difficult to identify relevant information.

I wanted to build an AI-powered solution that could understand document content, retrieve relevant information, and provide answers through a simple chat interface.

I also wanted to gain practical experience in modern AI engineering concepts such as:

- Retrieval-Augmented Generation (RAG).
- Natural Language Processing (NLP).
- Text Embeddings.
- Semantic Search.
- Vector Similarity.
- Large Language Model (LLM) Integration.
- Prompt Engineering.
- Document Processing.
- AI Application Development.

This project helped me understand how AI applications can combine document retrieval with language models to solve practical information retrieval problems.

---

## ❗ 3. Problem Statement

Traditional document searching has several limitations:

1. Users need to open and read multiple files manually.
2. Finding specific information across different document formats is time-consuming.
3. Traditional keyword searches may miss information expressed using different words.
4. Large documents contain unnecessary information that makes searching difficult.
5. General-purpose AI chatbots may generate answers that are not supported by the user's documents.
6. Users cannot easily understand which document content influenced an AI-generated answer.

### My Solution

I developed a Multi-Document RAG Assistant that:

- Processes multiple documents together.
- Extracts and organizes document content.
- Converts text into numerical embeddings.
- Finds relevant information using semantic similarity.
- Generates answers using retrieved document content.
- Separates document-grounded answers from general knowledge.
- Displays retrieved source chunks through RAG Trace.

---

## 🎯 4. Project Objectives

The main objectives of this project are:

- Build an interactive AI-powered document assistant.
- Support multiple document formats.
- Implement automated document ingestion and chunking.
- Generate semantic embeddings using Sentence-Transformers.
- Implement cosine similarity-based retrieval.
- Retrieve relevant document chunks using Top-K search.
- Reduce irrelevant retrieval using similarity thresholds.
- Implement document source filtering.
- Integrate Google's Gemini model for answer generation.
- Provide grounded-only and hybrid response modes.
- Improve retrieval transparency using RAG Trace.
- Handle large CSV datasets through disk-based batch processing workflows.

---

## 🏗️ 5. System Architecture

The project is organized into four main Python modules.

| Module | Responsibility |
|---|---|
| `app.py` | Streamlit interface and application workflow |
| `ingest.py` | Document extraction and text chunking |
| `vector_store.py` | Embedding generation and semantic retrieval |
| `assistant.py` | Gemini integration and response generation |

### Architecture Flow

```text
                 USER
                   |
                   v
           STREAMLIT UI
               app.py
                   |
                   v
          DOCUMENT UPLOAD
                   |
                   v
          DOCUMENT INGESTION
              ingest.py
                   |
                   v
          TEXT EXTRACTION
                   |
                   v
           TEXT CHUNKING
                   |
                   v
         EMBEDDING GENERATION
         all-MiniLM-L6-v2
                   |
                   v
           VECTOR STORAGE
            NumPy Matrix
                   |
                   v
            USER QUESTION
                   |
                   v
          QUERY EMBEDDING
                   |
                   v
          SEMANTIC SEARCH
          COSINE SIMILARITY
                   |
                   v
          TOP-K RETRIEVAL
                   |
                   v
          RETRIEVED CONTEXT
                   |
                   v
           GEMINI MODEL
            assistant.py
                   |
                   v
          GENERATED ANSWER
                   |
             +-----+-----+
             |           |
             v           v
        FINAL ANSWER   RAG TRACE
```

---

## ⚙️ 6. Complete Working Process

### Step 1: Document Upload

Users can upload multiple files through the Streamlit interface.

Supported formats:

- PDF
- DOCX
- CSV
- Excel
- TXT

The application accepts multiple files and processes their contents.

### Step 2: Document Ingestion

The `ingest.py` module extracts text from uploaded documents.

It also preserves useful metadata such as source filenames and page information where available.

### Step 3: Text Chunking

Large documents are divided into smaller text segments called chunks.

LangChain text splitters are used to create manageable chunks with overlapping content.

**Why chunking?**

- Makes retrieval more efficient.
- Helps identify relevant information.
- Reduces unnecessary context.
- Helps preserve contextual continuity through overlap.

### Step 4: Embedding Generation

I used the Sentence-Transformers model:

`all-MiniLM-L6-v2`

The model converts text chunks into numerical vector representations called embeddings.

These embeddings help the application understand semantic relationships between text.

### Step 5: Vector Storage

Generated embeddings are normalized and stored in a NumPy float32 matrix.

This matrix is used for similarity calculations and retrieval.

### Step 6: Semantic Search

When users enter a question, the application converts the question into an embedding using the same embedding model.

It calculates cosine similarity between the query embedding and stored document embeddings.

```python
scores = index @ query_vec
```

The application uses the resulting similarity scores to identify relevant document chunks.

### Step 7: Retrieval Filtering

I implemented retrieval refinements such as:

- Top-K retrieval.
- Minimum similarity threshold.
- Source-based filtering.
- Score-based ranking.

These techniques help reduce irrelevant chunks and improve the quality of retrieved context.

### Step 8: AI Answer Generation

The retrieved chunks and user question are passed to the Gemini model through the Google GenAI SDK.

The model generates a response based on the supplied context and selected response mode.

### Step 9: Display Results

The final answer is displayed in the Streamlit interface.

Users can also inspect retrieved document chunks through the RAG Trace section.

---

## 🤖 7. Key Features

### 1. Multi-Document Upload

Upload and query multiple documents simultaneously instead of processing one document at a time.

### 2. Multi-Format Document Support

Supports PDF, DOCX, CSV, Excel, and TXT files.

### 3. Semantic Search

Uses embeddings to retrieve information based on meaning rather than relying only on exact keyword matching.

### 4. Source Filtering

Allows users to filter retrieval results based on selected source documents.

### 5. Top-K Retrieval

Retrieves the most relevant chunks based on similarity scores.

### 6. Grounded-Only Response Mode

Generates answers using retrieved uploaded-document content.

The assistant is instructed to indicate when the retrieved information does not contain an answer.

### 7. Hybrid Response Mode

Separates responses into two sections:

**From Uploaded Documents**

Contains information retrieved from uploaded files.

**General Knowledge (Outside Uploaded Docs)**

Contains additional information generated using the model's general knowledge.

This helps users distinguish document-based information from additional AI-generated information.

### 8. RAG Trace – Retrieved Chunk Inspection

One of the important features of this project.

Users can inspect:

- Retrieved text chunks.
- Source document information.
- Similarity scores.
- Relevant retrieval results.

This feature helps understand and debug the retrieval process.

### 9. Large CSV Processing Design

For very large CSV datasets, the project is designed to support disk-based batch reading and row limits rather than depending entirely on browser-memory uploads.

This approach helps manage large datasets more efficiently.

---

## 🛠️ 8. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| VS Code | Development environment |
| Streamlit | Web application interface |
| Sentence-Transformers | Embedding generation |
| all-MiniLM-L6-v2 | Text embedding model |
| NumPy | Vector operations and similarity calculations |
| LangChain | Text splitting and chunking |
| Pandas | CSV and tabular data processing |
| OpenPyXL | Excel file processing |
| Google GenAI SDK | Gemini model integration |
| Gemini | AI answer generation |
| python-dotenv | Environment variable management |
| Git | Version control |
| GitHub | Source code hosting |

### Official Technology Resources

The following are the official resources for the technologies used in this project.

| Technology | Official Link |
|---|---|
| Python | https://www.python.org/downloads/ |
| Visual Studio Code | https://code.visualstudio.com/download |
| Git | https://git-scm.com/downloads |
| Streamlit | https://docs.streamlit.io/ |
| NumPy | https://numpy.org/ |
| Pandas | https://pandas.pydata.org/ |
| LangChain | https://docs.langchain.com/ |
| Sentence-Transformers | https://sbert.net/ |
| OpenPyXL | https://openpyxl.readthedocs.io/ |
| Google AI Studio | https://aistudio.google.com/ |
| Google GenAI SDK | https://googleapis.github.io/python-genai/ |
| python-dotenv | https://pypi.org/project/python-dotenv/ |
| GitHub | https://github.com/ |

---

## 📂 9. Project Folder Structure

```text
AI-Career-Intelligence/
│
├── app.py
│
├── ingest.py
│
├── vector_store.py
│
├── assistant.py
│
├── requirements.txt
│
├── .env
│
├── .gitignore
│
└── .streamlit/
    └── config.toml
```

### File Responsibilities

**app.py**

Main Streamlit application containing the user interface, document uploader, question input, response display, filters, session state, and RAG Trace.

**ingest.py**

Handles multi-format document reading, text extraction, metadata preservation, and chunking.

**vector_store.py**

Handles embedding generation, normalization, NumPy vector storage, cosine similarity, and retrieval filtering.

**assistant.py**

Handles Google Gemini API integration and grounded-only and hybrid response prompting.

**requirements.txt**

Contains the Python dependencies required by the project.

**.env**

Stores environment configuration such as the Gemini API key.

**.streamlit/config.toml**

Contains Streamlit server configuration, including upload-size settings.

---

## 💻 10. Prerequisites

Before running this project, the following software and services are required:

1. Python 3.
2. Visual Studio Code.
3. Git.
4. Google Gemini API key.
5. Required Python packages listed in `requirements.txt`.

### Python Environment

The project uses a Python virtual environment (`venv`) to manage project dependencies.

### Python Dependencies

- streamlit
- sentence-transformers
- numpy
- pandas
- langchain
- openpyxl
- google-genai
- python-dotenv
- Required PDF and DOCX parsing libraries

Refer to `requirements.txt` for the actual dependency versions.

---

## ▶️ 11. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project

```bash
cd AI-Career-Intelligence
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Gemini API Key

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your local browser.

---

## 🔧 12. Challenges Faced and Improvements

During development, I worked on several technical refinements.

| Challenge | Improvement |
|---|---|
| Retrieving irrelevant document chunks | Introduced similarity thresholds and Top-K retrieval |
| Processing multiple document sources | Implemented source metadata and filtering |
| Unnecessary template content in answers | Improved prompting and retrieval filtering |
| Zero-match retrieval results | Refined retrieval configuration |
| UI indentation error | Corrected Python indentation |
| RAG Trace disappearing after UI updates | Unified Streamlit session-state handling |
| Large CSV processing limitations | Designed disk-based batch processing workflows |
| Model integration changes | Updated the configured Gemini model |

These improvements helped me understand the importance of retrieval quality, application state management, and prompt design in practical RAG systems.

---

## 📊 13. What I Learned From This Project

By developing this application, I gained practical knowledge of:

- Python application development.
- Multi-format document processing.
- Natural Language Processing fundamentals.
- Text embeddings and vector representations.
- Semantic search.
- Cosine similarity.
- Retrieval-Augmented Generation architecture.
- LLM integration using Google's Gemini API.
- Prompt engineering.
- Streamlit application development.
- Session-state management.
- Debugging and error handling.
- Git and GitHub project management.

Most importantly, I learned how to connect document processing, semantic retrieval, and generative AI into one application.

---

## 🚀 14. Future Enhancements

I plan to improve this project with additional advanced RAG capabilities.

- Hybrid Search using BM25 and semantic retrieval.
- Reciprocal Rank Fusion (RRF).
- Cross-Encoder Reranking.
- Retrieval evaluation using Precision@K, Recall@K, and MRR.
- Answer evaluation using faithfulness and relevance metrics.
- Persistent vector database integration.
- Improved document-level citations.
- Better large-dataset processing.
- Application deployment.

These are planned enhancements and are not claimed as completed features.

---

## 👩‍💻 15. Developer

**Dukka Dhanalaxmi**

B.Tech – Data Science

Interested in Artificial Intelligence, Machine Learning, Python Development, and Data Science.

I enjoy building practical AI applications and continuously improving my technical and problem-solving skills.

### Connect With Me

- **GitHub:** https://github.com/DukkaDhanalaxmi
- **LinkedIn:** https://www.linkedin.com/in/dukka-dhanalaxmi-271823362/
- **Email:** dhanadukka7@gmail.com
- **Phone:** +91 9032977337

---

🌐 Live Demo

AI Career Intelligence – Multi-Document RAG Assistant

Try the live application:

https://ai-career-intelligence-rag-fdexogeydtqoj9pzdjthav.streamlit.app/

🚀 Launch AI Career Intelligence App

## ⭐ Support

If you find this project useful or interesting, feel free to explore the repository and share your feedback.

Thank you for visiting my project!

**Built with Python, Streamlit, Sentence-Transformers, NumPy, and Google Gemini.**
