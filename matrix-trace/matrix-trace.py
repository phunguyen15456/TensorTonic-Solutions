import numpy as np

def matrix_trace(A):
    A = np.array(A)   # chuyển list → numpy array
    total = 0
    for i in range(A.shape[0]):
        total += A[i][i]
    return total