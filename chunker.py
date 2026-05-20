def split_by_sections(text):
    chunks = text.split("## ")

    cleaned_chunks = []

    for chunk in chunks:
        chunk = chunk.strip()

        if chunk:
            cleaned_chunks.append(chunk)

    return cleaned_chunks