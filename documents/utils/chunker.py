def chunk_text(text: str, chunk_size=500, overlap=100):
    chunks = []
    start = 0
    index = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append({
            "content": chunk,
            "index": index
        })
        start = end - overlap
        index += 1

    return chunks
