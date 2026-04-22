import numpy as np

# Matrix creation
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)

# Addition
print("\nAddition:\n", A + B)

# Multiplication
print("\nMultiplication:\n", np.dot(A, B))

# Transpose
print("\nTranspose of A:\n", A.T)

# Determinant
det = np.linalg.det(A)
print("\nDeterminant of A:", det)

# Inverse (only if not singular)
if det != 0:
    print("\nInverse of A:\n", np.linalg.inv(A))
else:
    print("\nMatrix is singular (not invertible)")


    # Random matrix
matrix = np.random.randint(1, 10, (3,3))

print("Random Matrix:\n", matrix)

# Determinant
det = np.linalg.det(matrix)
print("\nDeterminant:", det)

# Check singular
if det == 0:
    print("Matrix is Singular")
else:
    print("Inverse:\n", np.linalg.inv(matrix))