import numpy as np

def cosine_similarity(a, b):

  """
  Compute cosine similarity between two 1D NumPy arrays.
  Returns: float in [-1, 1]
  """
  # Write code here
  vec_a = np.array(a)
  vec_b = np.array(b)

  dot_product = np.dot(vec_a, vec_b)

  magnitude_a = np.linalg.norm(vec_a)
  magnitude_b = np.linalg.norm(vec_b)

  if magnitude_a == 0 or magnitude_b == 0:
    return 0
  else:
    cosine_similarity = (dot_product) / (magnitude_a * magnitude_b)

  return cosine_similarity

  