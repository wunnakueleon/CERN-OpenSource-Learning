import warnings

def function_a():
    warnings.warn("Warning A", UserWarning)
    return 10

def function_b():
    warnings.warn("Warning B", DeprecationWarning)
    return 20

def function_c():
    warnings.warn("Warning C", RuntimeWarning)
    return 30
