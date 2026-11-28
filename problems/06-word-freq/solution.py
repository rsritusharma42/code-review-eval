def word_freq(text, counts={}):
    """Count how often each lower-cased word appears in text."""
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts
