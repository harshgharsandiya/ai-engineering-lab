# Graph RAG

[https://www.ibm.com/think/topics/graphrag]
- ds graph knowlegde graph
- relational structure of graphs to retrieve
- process information based on domain-specific queries.
- intro by microsoft in 2024

- nodes + edges + labels (attributes that define the category of a node and edge).

Example: 
Knowledge graph: 
Albert Einstein   —    developed   —   the theory of relativity.

- nodes are ‘Albert Einstein’ and ‘theory of relativity’, and the edge is ‘developed’.


# Components of Graph RAG

1. Query Processor
- user query is preprocessed to extract relevant information from the knowledge graph.
- techniques like name-entity recognition (NER) or relational extraction can be used to identify key entities and relationships in the query.
- Example: For the query "Who developed the theory of relativity?", the query processor would identify "Albert Einstein" as the relevant entity and "developed" as the relationship.

2. Retriever
- retrieves relevant nodes and edges from the knowledge graph based on the processed query.
- Unlike traditional RAG systems that rely on vector embeddings for text or images, GraphRAG retrievers handle graph-structured data by leveraging both semantic and structural signals.
- graph traversal algorithms, such as breadth-first search (BFS) or depth-first search (DFS), used to explore graphs.
- Advanced techniques like graph neural networks (GNNs), adaptive methods, and embedding Models can be employed to learn node embeddings that capture the graph's structure and semantics, improving retrieval performance.
- For the query "Who developed the theory of relativity?", the retriever locates the node "theory of relativity" in the graph and follows the "developed by" relationship to find "Albert Einstein."

3. Organizer
- The retrieved graph data is refined to remove irrelevant or noisy information through techniques like graph pruning, reranking and augmentation.
- It ensure that the retrieved graph is clean, compact and ready for processing while preserving critical contextual information.
- for the query "Who developed the theory of relativity?" the organizer refines the retrieved graph data by removing irrelevant nodes and edges, helping ensure only the relevant relationship, "Albert Einstein—developed—theory of relativity," is retained. 


4. Generator
- clean graph used to produce final output.
- This can involve generating text-based answers using LLMs or creating new graph structures for scientific tasks, such as molecule design or knowledge graph expansion.
-  For the query "Who developed the theory of relativity?", GraphRAG retrieves "Albert Einstein" from the graph and generates the answer: "Albert Einstein developed the theory of relativity."
- Generative AI techniques are used to synthesize the final response. 


[https://microsoft.github.io/graphrag/]

