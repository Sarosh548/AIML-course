for i in range(10):
    if i == 5:
        break
    print(i)


# Break in while
num = 0
while True:
    num += 1
    if num > 3:
        break
print("Stopped at:", num)