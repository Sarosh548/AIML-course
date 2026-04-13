def greet(name):
    """Simple greeting function"""
    return f"Hello, {name}!"

print(greet("Ali"))

# Default arguments
def power(base, exp=2):
    return base ** exp

print(power(3))      # 9
print(power(2, 10))  # 1024

# Lambda
square = lambda x: x * x
print(square(5))  # 25

# *args and **kwargs
def total(*args):
    return sum(args)
print(total(1,2,3,4))  # 10