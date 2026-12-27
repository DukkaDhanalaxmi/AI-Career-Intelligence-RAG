import numpy as np
from sentence_transformers import SentenceTransformer

_embed_model = None


def get_embed_model():
    global _embed_model
    if _embed_model is None:
        _embed_model = SentenceTransformer("all-MiniLM-L6-v2")
    return _embed_model


def build_faiss_index(chunks):
    model = get_embed_model()
    embeddings = model.encode(chunks, normalize_embeddings=True).astype("float32")
    return embeddings, chunks


def retrieve_top_k(
    query,
    index,
    chunks,
    k=8,
    min_score=0.25,
    allowed_sources=None,
):
    model = get_embed_model()
    query_vec = model.encode([query], normalize_embeddings=True).astype("float32")[0]
    scores = index @ query_vec
    top_indices = np.argsort(scores)[::-1]

    results = []
    for idx in top_indices:
        i = int(idx)
        score = float(scores[i])
        chunk_text = chunks[i]

        if allowed_sources:
            if not any(chunk_text.startswith(f"[{src}") for src in allowed_sources):
                continue

        if score < min_score and len(results) >= 3:
            continue

        results.append({"text": chunk_text, "score": score})
        if len(results) >= k:
            break

    return results