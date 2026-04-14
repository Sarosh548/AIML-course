class AgeError(Exception):
    def __init__(self, age, msg="Age must be between 0 and 120"):
        self.age = age
        self.msg = msg
        super().__init__(self.msg)

def validate_age(age):
    if age < 0 or age > 120:
        raise AgeError(age)
    print(f"Valid age: {age}")

try:
    validate_age(150)
except AgeError as e:
    print(f"Error: {e.msg}. Got: {e.age}")