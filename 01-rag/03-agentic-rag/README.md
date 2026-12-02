## Agentic RAG

- Agentic RAG lets an LLM decide whether retrieval is needed.
- The LLM can choose a search query, retrieve information, and inspect the results.
- If the results are insufficient, it can search again or use another tool.
- It stops when it has enough information to answer.

Architecuture

LLM → decide → retrieve → observe → decide again

- there can be multiple tool like vector, keywork, sql, api's etc

Tasks

- similarity search --> hybrid search --> reranking
- time + token calculation
- evaluation accuaracy
- context compressions

- for this we we used collection which we chunk in 01 naive chroma db using pdfmupdf block method

Phase 1 Architecure

```
user query --> llm <--> agentic loop -- ---> final answer
                           |
                        tool call : - vector db
                                    - file read
```
