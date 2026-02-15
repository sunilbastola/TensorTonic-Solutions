import numpy as np

def mean_squared_error(y_pred, y_true):
    """
    Returns: float MSE
    """
    # Write code here
    y_pred = np.array(y_pred)
    y_true = np.array(y_true)

    mse_loss = (y_true - y_pred) ** 2
    mse_loss = np.mean(mse_loss)
    return mse_loss
