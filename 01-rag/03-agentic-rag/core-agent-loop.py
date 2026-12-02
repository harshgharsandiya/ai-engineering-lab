
# These two functions represent your LLM and vector DB.
def llm(history):
    """Return either a tool call or a final answer."""
    pass

def retrieve(query):
    """Search the vector database."""
    pass


def agentic_rag(question, max_steps=3):
    history = [{"role": "user", "content": question}]

    for _ in range(max_steps):
        decision = llm(history)

        if "answer" in decision:
            return decision["answer"]

        query = decision["query"]
        documents = retrieve(query)

        history.append({
            "role": "assistant",
            "content": f"Searching: {query}"
        })

        history.append({
            "role": "tool",
            "content": str(documents)
        })

    return llm(history)["answer"]
