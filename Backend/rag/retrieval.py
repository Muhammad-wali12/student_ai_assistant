
import numpy as np

from rag.embeddings import generate_embeddings


def retrieve_relevant_chunks(
    question,
    chunks,
    chunk_embeddings,
    top_k=3
):

    if not chunks:
        return []

    question_embedding = generate_embeddings([question])[0]

    # Embeddings are normalized, so dot product gives cosine similarity
    similarities = np.dot(
        chunk_embeddings,
        question_embedding
    )

    # Get indices of the most relevant chunks
    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in top_indices:
        results.append(chunks[index])

    return results
