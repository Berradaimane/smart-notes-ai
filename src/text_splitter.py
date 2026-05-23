

def split_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 50,
) -> list[str]:
    """
    Split `text` into chunks of `chunk_size` characters with `overlap` chars
    of shared content between consecutive chunks.

    Parameters
    ----------
    text : str
        The full document text to split.
    chunk_size : int
        Target size of each chunk in characters (default 500).
    overlap : int
        Number of characters to repeat between consecutive chunks (default 50).

    Returns
    -------
    list[str]
        A list of text chunks.  Empty list if input is empty.
    """

    if not text or not text.strip():
        return []

    chunks = []
    step = chunk_size - overlap      # how many chars we advance each iteration
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:                    # skip empty chunks
            chunks.append(chunk)

        start += step                # slide the window forward

    return chunks


def split_text_by_sentences(
    text: str,
    max_chunk_chars: int = 600,
) -> list[str]:
    """
    Alternative splitter: tries to keep sentences intact by splitting on
    sentence boundaries ('. ', '? ', '! ', '\n\n') before hitting the char
    limit.  Produces more natural-reading chunks than raw character slicing.

    Parameters
    ----------
    text : str
        Full text to split.
    max_chunk_chars : int
        Soft max length of each chunk in characters (default 600).

    Returns
    -------
    list[str]
        A list of sentence-aware text chunks.
    """

    import re

    
    sentences = re.split(r'(?<=[.?!])\s+|\n\n+', text)

    chunks = []
    current_chunk = ""

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue

       
        if len(current_chunk) + len(sentence) > max_chunk_chars and current_chunk:
            chunks.append(current_chunk.strip())
            current_chunk = sentence
        else:
            current_chunk += " " + sentence

   
    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks
