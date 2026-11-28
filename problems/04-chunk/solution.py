def chunk(items, size):
    """Split items into consecutive lists of length size; the last list may be shorter."""
    if size < 1:
        raise ValueError("size must be at least 1")
    return [items[i:i + size] for i in range(0, len(items), size)]
