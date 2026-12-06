"""RAG Ingestion Pipeline: Documents -> Chunking -> Embeddings -> Vector DB."""

from typing import List


def chunk_document(text: str, chunk_size: int = 400, overlap: int = 50) -> List[str]:
    """Split a source document into overlapping text chunks."""
    if chunk_size <= overlap:
        raise ValueError("chunk_size must be greater than overlap")
    chunks: List[str] = []
    step = chunk_size - overlap
    for start in range(0, len(text), step):
        chunks.append(text[start : start + chunk_size])
    return chunks


def generate_embedding(chunk: str) -> List[float]:
    """Produce a deterministic lightweight embedding vector placeholder."""
    length = float(len(chunk))
    checksum = float(sum(ord(ch) for ch in chunk) % 1000) / 1000.0
    return [length, checksum]


def ingest_to_vector_db(documents: List[str]) -> int:
    """Process Documents -> Chunking -> Embeddings -> Vector DB."""
    vector_store = []
    for doc in documents:
        for chunk in chunk_document(doc):
            vector_store.append({"chunk": chunk, "vector": generate_embedding(chunk)})
    return len(vector_store)


if __name__ == "__main__":
    count = ingest_to_vector_db(["Azure Multi-Region Landing Zone HLD for India and USA."])
    print(f"Indexed {count} vectors into Vector DB.")
