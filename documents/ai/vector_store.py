import faiss
import numpy as np
import os

VECTOR_DIM = 384  # all-MiniLM-L6-v2 output size
INDEX_PATH = "faiss.index"

def create_faiss_index():
    return faiss.IndexFlatL2(VECTOR_DIM)

def save_index(index):
    faiss.write_index(index, INDEX_PATH)

def load_index():
    if os.path.exists(INDEX_PATH):
        return faiss.read_index(INDEX_PATH)
    return create_faiss_index()
