def clean_chunks(chunks):
    """
    Remove duplicates, clean text, and merge chunks
    """
    seen = set()
    cleaned = []

    for text in chunks:
        text = text.strip()

        # remove separators / noise
        text = text.replace("--------------------------------------------------------", "")
        text = text.replace("==========================================", "")

        if text and text not in seen:
            seen.add(text)
            cleaned.append(text)

    # merge into one readable answer
    return "\n\n".join(cleaned)
