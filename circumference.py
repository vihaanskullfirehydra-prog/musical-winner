import math

def get_radius():
    while True:
        try:
            return float(input("Enter the radius: "))
        except ValueError:
            print("Invalid input. Try again.")

def circumference(r):
    return 2 * math.pi * r

r = get_radius()
print("Circumference:", circumference(r))
