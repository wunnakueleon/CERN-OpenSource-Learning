import warnings


def calculate_sum(a, b):
    warnings.warn("This function is deprecated", DeprecationWarning)
    return new_sum(a, b)

def new_sum(a, b):
    warnings.warn("This function is deprecated", DeprecationWarning)
    return a + b

print(calculate_sum(2, 2))
# print(new_sum(2, 2))