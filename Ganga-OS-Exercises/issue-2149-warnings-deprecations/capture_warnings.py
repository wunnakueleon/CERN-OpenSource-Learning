import warnings

# Capturing the warnings
with warnings.catch_warnings(record=True) as captured:
    # We will use 'always' here because it will capture every single warning
    warnings.simplefilter("always", DeprecationWarning)

    for i in range(3):
        warnings.warn("Warning Example", DeprecationWarning)

print(len(captured))
