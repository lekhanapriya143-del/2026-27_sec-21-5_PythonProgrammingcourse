# Example solution: raise an exception
try:
    age = int(input("Enter age: "))
    if age < 0:
        raise ValueError("Age cannot be negative.")
    print("Valid age:", age)
except ValueError as err:
    print("Error:", err)
# Example solution: InvalidSpeedError for vehicle speed
class InvalidSpeedError(Exception):
    pass


