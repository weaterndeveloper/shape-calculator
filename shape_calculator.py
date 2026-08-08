import math

print("===================================")
print("       SHAPE CALCULATOR")
print("===================================")

shape = input(
    "Choose shape (square, rectangle, triangle, circle, "
    "cube, cuboid, sphere, cylinder): "
).lower()

operation = input(
    "Choose operation (area, perimeter, surface area, volume): "
).lower()


# ---------------- SQUARE ----------------

if shape == "square":

    side = float(input("Enter side: "))

    if operation == "area":
        result = side * side

    elif operation == "perimeter":
        result = 4 * side

    else:
        print("That operation is not available for a square.")
        result = None


# ---------------- RECTANGLE ----------------

elif shape == "rectangle":

    length = float(input("Enter length: "))
    breadth = float(input("Enter breadth: "))

    if operation == "area":
        result = length * breadth

    elif operation == "perimeter":
        result = 2 * (length + breadth)

    else:
        print("That operation is not available for a rectangle.")
        result = None


# ---------------- TRIANGLE ----------------

elif shape == "triangle":

    if operation == "area":

        base = float(input("Enter base: "))
        height = float(input("Enter height: "))

        result = 0.5 * base * height

    elif operation == "perimeter":

        a = float(input("Enter side 1: "))
        b = float(input("Enter side 2: "))
        c = float(input("Enter side 3: "))

        result = a + b + c

    else:
        print("That operation is not available for a triangle.")
        result = None


# ---------------- CIRCLE ----------------

elif shape == "circle":

    radius = float(input("Enter radius: "))

    if operation == "area":
        result = math.pi * radius ** 2

    elif operation == "perimeter":
        result = 2 * math.pi * radius

    else:
        print("That operation is not available for a circle.")
        result = None


# ---------------- CUBE ----------------

elif shape == "cube":

    side = float(input("Enter side: "))

    if operation == "area":
        result = 6 * side ** 2

    elif operation == "surface area":
        result = 6 * side ** 2

    elif operation == "volume":
        result = side ** 3

    elif operation == "perimeter":
        result = 12 * side

    else:
        print("That operation is not available for a cube.")
        result = None


# ---------------- CUBOID ----------------

elif shape == "cuboid":

    length = float(input("Enter length: "))
    breadth = float(input("Enter breadth: "))
    height = float(input("Enter height: "))

    if operation == "surface area":
        result = 2 * (
            length * breadth +
            breadth * height +
            length * height
        )

    elif operation == "volume":
        result = length * breadth * height

    else:
        print("That operation is not available for a cuboid.")
        result = None


# ---------------- SPHERE ----------------

elif shape == "sphere":

    radius = float(input("Enter radius: "))

    if operation == "surface area":
        result = 4 * math.pi * radius ** 2

    elif operation == "volume":
        result = (4 / 3) * math.pi * radius ** 3

    else:
        print("That operation is not available for a sphere.")
        result = None


# ---------------- CYLINDER ----------------

elif shape == "cylinder":

    radius = float(input("Enter radius: "))
    height = float(input("Enter height: "))

    if operation == "surface area":
        result = 2 * math.pi * radius * (radius + height)

    elif operation == "volume":
        result = math.pi * radius ** 2 * height

    else:
        print("That operation is not available for a cylinder.")
        result = None


# ---------------- INVALID SHAPE ----------------

else:

    print("Invalid shape.")
    result = None


# ---------------- RESULT ----------------

if result is not None:
    print(f"\nResult = {result:.2f}")
            