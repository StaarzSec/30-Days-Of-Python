import numpy as np

numbers = np.array([1, 2, 3, 4, 5])
print(numbers + 10, numbers * 2, numbers ** 2)
print(numbers.shape, numbers.dtype, numbers.size)

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(matrix[0], matrix[:, 1], matrix[1, 2])
print(matrix[::-1, ::-1])
print(matrix.reshape(1, 9).flatten())

print(np.zeros((2, 3), dtype=int))
print(np.arange(0, 11, 2))
print(np.linspace(1, 5, 5))

normal = np.random.normal(79, 15, 1000)
print(normal.min(), normal.max(), normal.mean(), np.median(normal), normal.std())

print(np.dot([1, 2, 3], [4, 5, 6]))
print(np.linalg.solve([[2, 1], [1, -1]], [5, 1]))
