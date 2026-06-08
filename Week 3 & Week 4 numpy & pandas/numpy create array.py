import numpy as np

# From list
a = np.array([1, 2, 3, 4, 5])

# Built-in methods
zeros = np.zeros((3, 3))
ones  = np.ones((2, 4))
eye   = np.eye(3)
rng   = np.arange(0, 10, 2)    # [0,2,4,6,8]
lin   = np.linspace(0, 1, 5)   # 5 evenly spaced

# Random
rand  = np.random.rand(3, 3)   # uniform [0,1)
randn = np.random.randn(3, 3)  # standard normal

print(a.shape, a.dtype, a.ndim)