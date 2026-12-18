import warnings

# Making the Warning b to disapper 

warnings.simplefilter("ignore", DeprecationWarning)

def function_a():
    warnings.warn("Warning A", UserWarning)

def function_b():
    warnings.warn("Warning B", DeprecationWarning)

function_a()
function_b()


print("Finished")

