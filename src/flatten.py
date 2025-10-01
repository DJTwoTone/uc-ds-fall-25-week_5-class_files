def flatten(nested):
    """Flatten a nested list of lists into a single list; lists only are nestable."""
    out = []
    def walk(x):
        if isinstance(x, list):
            for y in x:
                walk(y)
        else:
            out.append(x)
    walk(nested)
    return out
