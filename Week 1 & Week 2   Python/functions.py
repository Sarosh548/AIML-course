def greet(name):
    """Simple greeting function"""
    return f"Hello, {name}!"

print(greet("Ali"))

# Default arguments
def power(base, exp=2):
    return base ** exp

print(power(3))     
print(power(2, 10))  

# Lambda
square = lambda x: x * x
print(square(5)) 

# *args and **kwargs
def total(*args):
    return sum(args)
print(total(1,2,3,4))  