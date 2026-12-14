import numpy as np

marks = np.array([[70, 80, 90],
                  [60, 75, 85],
                  [88, 92, 79],
                  [55, 65, 70]])

print("shape", marks.shape)
print("dtype", marks.dtype)
print("size", marks.size)

print("slice:\n", marks[:2, -1:])

print("Student average", np.round(marks.mean(axis=1),2))
print("subject average", marks.mean(axis=0))

print("with grace marks:\n", marks + 5)

weights = np.array([0.3, 0.3, 0.4])
print("weighted scores:", np.dot(marks, weights))

arr = np.arange(12).reshape(3,4)
print("reshaped:\n", arr)