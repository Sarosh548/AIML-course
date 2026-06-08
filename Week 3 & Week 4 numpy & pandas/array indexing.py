import numpy as np
arr = np.array([[1,2,3],[4,5,6],[7,8,9]])

print(arr[0, 0])    # 1
print(arr[1, 2])    # 6
print(arr[-1, -1])  # 9

# Logical indexing
a = np.array([1,2,3,4,5,6])
mask = a > 3
print(a[mask])      # [4 5 6]
print(a[a % 2 == 0])  # [2 4 6]