import numpy as np

def minmax_scale(X, axis=0, eps=1e-12):
  """
  Scale X to [0,1]. If 2D and axis=0 (default), scale per column.
  Return np.ndarray (float).
  """
  # Write code here

  X = np.asanyarray(X, dtype = np.float64) # Converting to numpy array
  
  min = np.min(X, axis = axis, keepdims = True) # Using keepdims = True for broadcasting.
  max = np.max(X, axis = axis, keepdims = True)

  range = max - min
  # data_range[data_range == 0] = eps

  normalized_data = (X - min) / (range + eps)

  return normalized_data
  

  
  

    