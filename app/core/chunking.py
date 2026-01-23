import tiktoken

def chunk_text(
    text: str,
    max_tokens: int = 300,
    overlap: int = 50,
    model: str = "gpt-4o-mini"
):
    enc = tiktoken.encoding_for_model(model)
    tokens = enc.encode(text)

    chunks = []
    start = 0

    while start < len(tokens):
        end = start + max_tokens
        chunk_tokens = tokens[start:end]
        chunks.append(enc.decode(chunk_tokens))
        start = end - overlap

    return chunks
