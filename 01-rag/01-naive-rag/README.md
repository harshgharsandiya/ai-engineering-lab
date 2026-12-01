# Naive RAG – From Scratch

## Goal

Build a simple RAG system to understand the complete ingestion and retrieval workflow before exploring advanced RAG architectures.

## Architecture

### 1. Ingestion Pipeline

```text
Documents
    ↓
Data Parsing
    ↓
Chunking
    ↓
Embedding
    ↓
Vector Database
```

### 2. Retrieval Pipeline

```text
User Query
    ↓
Query Embedding
    ↓
Vector Search (ChromaDB)
    ↓
Top-K Relevant Chunks
    ↓
Context + User Query
    ↓
LLM
    ↓
Final Response
```

## Tech Stack

| Component       | Technology                   |
| --------------- | ---------------------------- |
| PDF Parsing     | PyMuPDF                      |
| Embedding Model | BAAI/bge-base-en-v1.5        |
| Vector Database | ChromaDB                     |
| LLM             | openai/gpt-oss-120b via Groq |
| Language        | Python                       |

## Implementation Approach

- Implement the intermediate processes from scratch to understand their working.
- Use PyMuPDF for PDF text extraction.
- Generate document and query embeddings using the same embedding model.
- Store document chunks, embeddings, and metadata in ChromaDB.
- Retrieve the top-K relevant chunks for each query.
- Pass retrieved context and the original query to the LLM.

## Chunking Strategy

Experiment with different chunking strategies:

1. **Fixed-size chunking:** Split text based on a predefined character or token limit.
2. **Document-structure chunking:** Split based on sentences, paragraphs, or PDF text blocks.
3. **LLM-based chunking:** Use an LLM to identify meaningful semantic boundaries.

**Current choice: Document-structure chunking**

- Sentence-based chunking.
- Paragraph-based chunking using PyMuPDF text blocks.

**Reason:** Fixed-size chunking is too basic for the initial experiment, while LLM-based chunking adds processing time. PyMuPDF text blocks provide a practical structure-aware approach.

## Scope

Focus on understanding these core components:

- Document parsing
- Chunking
- Embedding generation
- Vector storage
- Similarity search
- Context construction
- LLM response generation

Advanced techniques will be explored after completing this basic RAG implementation.

# RAG Learning Notes – Errors & Learnings

## 1. TypeError During Sentence-Based Chunking

**Error:** `expected str instance, int found`

- Checked data types using `type(pages)` and `type(pages[0])`.
- Found that `pages[0]` was `bytes`, not `str`.
- Root cause: `.encode("utf-8")` converts a string into bytes.
- Iterating over bytes returns integers instead of characters.

**Solution:** Use `page.get_text()` directly without encoding.

## 2. Extracting Paragraphs Using PyMuPDF

**Problem:** Normal text extraction did not preserve paragraph boundaries using `\n\n`.

- PDF line breaks do not always represent paragraph boundaries.
- Used `page.get_text("blocks")` instead.
- Text blocks group text positioned together on a page.
- This provides better structure-based chunking.

**Learning:** PDF text blocks are useful for structure-aware chunking, but one block is not guaranteed to be one semantic paragraph.

## 3. SentenceTransformer with ChromaDB

**Error:** `Expected EmbeddingFunction.__call__ signature...`

**Cause:**

- ChromaDB expects a specific embedding function interface.
- SentenceTransformer has a different interface.
- Passing the model directly as `embedding_function` causes a compatibility error.

**Solution:** Generate embeddings manually using `model.encode()` and pass them through `embeddings` when adding documents to ChromaDB.

**Important:** Use the same embedding model for document and query embeddings.

## 4. Understanding ChromaDB Query Results

- Results are nested lists.
- Outer list = queries.
- Inner list = retrieved documents.
- `[0]` selects the first query's results, NOT the first document.
- If `n_results=3`, `[0]` contains all 3 retrieved documents.

```python
documents = res["documents"][0]
metadatas = res["metadatas"][0]
```

Use `zip(documents, metadatas)` to process corresponding documents and metadata.
