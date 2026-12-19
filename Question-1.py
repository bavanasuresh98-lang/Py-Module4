# Classes and Objects in Python - Calculate the Area of a Circle
import math


class cse:
    def mech(self, r):
        area = math.pi * r * r
        print(f"Area of the circle: {area:.2f}")


radius = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(radius)
