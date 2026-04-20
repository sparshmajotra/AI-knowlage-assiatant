import numpy as np
from .embeddings import embed_text
from .vector_store import load_index, save_index

def index_chunks(chunks):
    index = load_index()
    vectors = []

    for chunk in chunks:
        vector = embed_text(chunk.content)
        vectors.append(vector)

    vectors = np.array(vectors).astype("float32")
    index.add(vectors)
    save_index(index)
