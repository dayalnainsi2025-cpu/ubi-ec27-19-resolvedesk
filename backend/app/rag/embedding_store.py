
import ollama
from sqlalchemy import text

from app.database import SessionLocal
from app.rag.document_loader import load_policy_documents


EMBEDDING_MODEL = "nomic-embed-text"


def generate_embeddings(chunks):
    """Generate an embedding for every policy chunk."""

    embedded_chunks = []

    for index, chunk in enumerate(chunks, start=1):
        response = ollama.embeddings(
            model=EMBEDDING_MODEL,
            prompt=chunk["chunk_text"]
        )

        embedding = response["embedding"]

        if len(embedding) != 768:
            raise ValueError(
                f"Unexpected embedding dimensions: {len(embedding)}"
            )

        embedded_chunks.append({
            **chunk,
            "embedding": "[" + ",".join(map(str, embedding)) + "]"
        })

        print(f"Embedded {index}/{len(chunks)} chunks")

    return embedded_chunks


def store_embeddings(embedded_chunks):
    """Store all policy chunks and embeddings in PostgreSQL."""

    insert_query = text("""
        INSERT INTO policy_chunks (
            policy_id,
            policy_name,
            section_title,
            chunk_text,
            embedding
        )
        VALUES (
            :policy_id,
            :policy_name,
            :section_title,
            :chunk_text,
            CAST(:embedding AS vector)
        )
    """)

    with SessionLocal() as session:
        with session.begin():
            # Replace previous policy chunks during re-indexing.
            session.execute(text("DELETE FROM policy_chunks"))

            session.execute(insert_query, embedded_chunks)


def main():
    print("Loading policy documents...")

    chunks = load_policy_documents()
    print(f"Total chunks: {len(chunks)}")

    print("\nGenerating embeddings...")

    embedded_chunks = generate_embeddings(chunks)

    print("\nStoring embeddings in PostgreSQL...")

    store_embeddings(embedded_chunks)

    print("\nAll policy embeddings stored successfully!")
    print(f"Total records inserted: {len(embedded_chunks)}")


if __name__ == "__main__":
    main()
