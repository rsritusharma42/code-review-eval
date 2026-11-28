def moving_average(xs, k):
    """Return the average of every window of k consecutive items in xs."""
    if k <= 0:
        raise ValueError("k must be positive")
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]
