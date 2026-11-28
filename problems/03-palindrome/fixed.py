def is_palindrome(s):
    """True if s reads the same both ways, ignoring case and any character that is not a letter or digit."""
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]
