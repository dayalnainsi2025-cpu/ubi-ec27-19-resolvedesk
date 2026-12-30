
import ollama
from sqlalchemy import text

from app.database import SessionLocal


EMBEDDING_MODEL = "nomic-embed-text"


def retrieve_policy_chunks(question, top_k=5):
    """
    Retrieve the most relevant policy chunks
    using cosine similarity.
    """

    # Step 1: Convert the question into an embedding
    response = ollama.embeddings(
        model=EMBEDDING_MODEL,
        prompt=question
    )

    query_embedding = response["embedding"]

    if len(query_embedding) != 768:
        raise ValueError("Query embedding must have 768 dimensions.")

    embedding_string = "[" + ",".join(
        map(str, query_embedding)
    ) + "]"

    # Step 2: Search PostgreSQL using cosine distance
    search_query = text("""
        SELECT
            id,
            policy_id,
            policy_name,
            section_title,
            chunk_text,
            1 - (embedding <=> CAST(:query_embedding AS vector))
                AS similarity_score
        FROM policy_chunks
        WHERE embedding IS NOT NULL
        ORDER BY embedding <=> CAST(:query_embedding AS vector)
        LIMIT :top_k
    """)

    with SessionLocal() as session:
        results = session.execute(
            search_query,
            {
                "query_embedding": embedding_string,
                "top_k": top_k
            }
        ).mappings().all()

    # Step 3: Return retrieved policy information
    return [dict(result) for result in results]


if __name__ == "__main__":

    test_question = (
       "Which courier company will deliver my order?"
    )

    results = retrieve_policy_chunks(test_question)

    print("\nQuestion:", test_question)
    print("\nRetrieved Policy Chunks:")

    for index, result in enumerate(results, start=1):
        print(f"\n--- Result {index} ---")
        print("Policy ID:", result["policy_id"])
        print("Policy:", result["policy_name"])
        print("Section:", result["section_title"])
        print("Similarity:", round(float(result["similarity_score"]), 4))
        print("Content:", result["chunk_text"][:400])
