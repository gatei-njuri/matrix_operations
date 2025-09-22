import numpy as np

A = np.array([[1,2],[3,4]])
B = np.array([[5, 6],[7, 8]])

print(f"A:")
print(A)

print(f"B:")
print(B)

#1. Element wise addition
addition = A+B
print(f"Element wise addition(A+B):")
print(addition)

#2.Element wise Multiplication
multiplication = A*B
print(f"Elementwise multiplication(A*B):")
print(multiplication)

#3. Matrix product
matrix_product = A @ B
print(f"Matrix product(A@B): ")
print(matrix_product)


