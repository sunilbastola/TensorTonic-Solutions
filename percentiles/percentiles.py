import numpy as np

def percentiles(x, q):
    """
    Compute percentiles using linear interpolation.
    """
    
    # Write code here
    # Convert into numpy arrays
    x = np.array(x)
    q = np.array(q)

    x = np.sort(x)

    percentiles = np.percentile(x, q, method = "linear")

    return percentiles