def word_freq(text, counts=None):
    """Count how often each lower-cased word appears in text."""
    counts = {} if counts is None else counts
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts
