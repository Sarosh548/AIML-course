for i in range(5):
    print(i)             # 0 1 2 3 4

fruits = ['apple','banana','mango']
for fruit in fruits:
    print(fruit)

# with enumerate
for idx, val in enumerate(fruits):
    print(idx, val)

# list comprehension
squares = [x**2 for x in range(10)]
print(squares)