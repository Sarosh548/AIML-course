try:
    num = int(input("Enter a number: "))
    result = 10 / num
    print("Result:", result)
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Invalid input — enter a number!")
except Exception as e:
    print("Error:", e)
else:
    print("Success!")
finally:
    print("This always runs.")