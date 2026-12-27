# AI Career Intelligence – Multi-Document RAG Assistant

## Overview

AI Career Intelligence is a Python-based Retrieval-Augmented Generation (RAG) application that enables users to upload and query multiple documents simultaneously.

The application supports PDF, DOCX, CSV, Excel, and TXT files. It uses semantic search to retrieve relevant document content and Google Gemini to generate contextual answers.

## Key Features

- Multi-document upload and processing.
- Supports PDF, DOCX, CSV, Excel, and TXT.
- Automatic text extraction and overlapping chunking.
- Semantic embeddings using Sentence-Transformers.
- Cosine similarity-based retrieval using NumPy.
- Top-K retrieval and similarity threshold filtering.
- Source-based document filtering.
- Grounded-only and hybrid response modes.
- RAG Trace for inspecting retrieved chunks and similarity scores.
- Streamlit-based interactive interface.

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- Sentence-Transformers
- all-MiniLM-L6-v2
- NumPy
- LangChain
- Pandas
- OpenPyXL
- python-dotenv

## Architecture

1. Document Ingestion – Extracts content from uploaded files.
2. Text Chunking – Splits documents into manageable overlapping chunks.
3. Embedding Generation – Converts chunks into numerical vectors.
4. Semantic Retrieval – Finds relevant chunks using cosine similarity.
5. Answer Generation – Uses Gemini to generate responses based on retrieved context.
6. RAG Trace – Displays retrieved chunks and their similarity scores.

## Response Modes

**Grounded-Only Mode:** Generates answers using retrieved uploaded-document content.

**Hybrid Mode:** Separates document-grounded information from general knowledge.

## Learning Outcomes

- Practical implementation of Retrieval-Augmented Generation.
- Semantic search and embedding generation.
- Multi-format document processing.
- LLM integration with Google Gemini.
- Retrieval debugging and transparency.
- Building AI applications using Streamlit.

## Future Enhancements

- Hybrid search combining keyword and semantic retrieval.
- Reciprocal Rank Fusion (RRF).
- Cross-encoder reranking.
- Retrieval evaluation using Recall@K, Precision@K, and MRR.
- Persistent vector storage.
- Improved source citations and document-level references.
