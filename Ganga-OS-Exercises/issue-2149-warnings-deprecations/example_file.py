import warnings

def add(a, b):
    warnings.warn("Example warning for Pytest", DeprecationWarning)
    return a+b




