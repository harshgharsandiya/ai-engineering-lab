# RAG with Memory – Notes

## 1. Concept

RAG with Memory extends Naive RAG by allowing the system to remember previous conversations and retrieve relevant information when needed.

## 2. Types of Memory

- **Short-term memory:** Stores recent conversation messages, usually in the context window.
- **Long-term memory:** Stores useful information persistently for future conversations.

## 3. Memory Retrieval

Memory retrieval works similarly to document retrieval in Naive RAG.

- Past memories are converted into embeddings and stored in a Memory Vector DB.
- The current user query is converted into an embedding.
- Vector similarity search retrieves relevant past memories.
- Retrieved memories are passed to the LLM along with the current query.

**Important:** We query the Memory Vector DB using the current user query, not past memories.

## 4. Memory Lifecycle

```text
User Query
    ↓
Retrieve Relevant Past Memories
    ↓
Current Query + Retrieved Memories
    ↓
LLM
    ↓
Generate Response
    ↓
Extract Useful Information
    ↓
Generate Memory Embeddings
    ↓
Store in Memory Vector DB
```

## 5. Important Components

- **Memory Storage:** Stores useful information from conversations.
- **Memory Embedding:** Converts memories into vectors.
- **Memory Retrieval:** Finds relevant memories using the current query.
- **Memory Update:** Extracts and stores useful new information.

## 6. Key Difference

| Naive RAG                         | RAG with Memory                         |
| --------------------------------- | --------------------------------------- |
| Retrieves external documents      | Retrieves past memories                 |
| Uses document vector DB           | Uses memory vector DB                   |
| No persistent conversation memory | Supports persistent memory              |
| Answers using document context    | Answers using document + memory context |

**Remember:** Memory retrieval and document retrieval are separate operations. They can use separate vector DB collections or databases.

**Interesting**: Conversational memory can work independently without external documents by storing and retrieving relevant past conversation memories.

# Conversational Memory RAG

## Goal

Build a simple conversational memory system using vector search, focusing on memory retrieval and storage rather than document parsing and chunking.

## Architecture

### 1. Memory Retrieval

```text
User Query
    ↓
Memory Vector DB
    ↓
Retrieved Memories (if available)
    +
Current User Query
    ↓
LLM
    ↓
Response
```

### 2. Memory Storage

```text
LLM Response
     +
User Query
     ↓
Memory Extraction (LLM)
     ↓
Useful Information?
     ↓
Generate Embeddings
     ↓
Store in Vector DB
```

## Implementation Details

- **Embedding Model:** BAAI/bge-base-en-v1.5
- **Vector Database:** ChromaDB
- **LLM:** openai/gpt-oss-120b via Groq
- **Unique IDs:** Python `uuid` library (`uuid.uuid4()`) for each new memory.
- **Memory Extraction:** Use an LLM to extract useful, long-term information from conversations.
- **No Useful Information:** Return exactly `NONE` when no useful memory is found. Check this value in Python to prevent unnecessary storage.

## Scope

- Retrieve relevant memories using the current user query.
- Pass retrieved memories and the current query to the LLM.
- Extract useful information from the conversation.
- Generate embeddings and store new memories.
- Keep the implementation focused on conversational memory without external document retrieval.

## Remaining Tasks

- [ ] Memory deduplication.
- [ ] Update existing memories instead of storing duplicates.
- [ ] Remove outdated or irrelevant memories.
- [ ] Manage retrieved context to stay within the LLM context window.
- [ ] Memory summarization to reduce unnecessary storage and context usage.
- [ ] Memory per session

**Note:** The vector database can grow independently of the LLM context window. Only relevant retrieved memories should be passed to the LLM, with an appropriate context limit.
