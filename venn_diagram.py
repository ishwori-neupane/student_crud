
import math

print(math.pi)
print(math.sqrt(16))


def area(radius):
    return math.pi * radius**2


def circumference(radius):
    return 2 * math.pi * radius


if __name__ == '__main__':
    radius = float(input("Enter the radius of the circle: "))

    print(f"Area of the circle is: {area(radius):.2f}")
    print(f"Circumference of the circle is: {circumference(radius):.2f}")

    radius = 3

    circle_area = area(radius)
    circle_circumference = circumference(radius)

    print(f"Area of the circle is: {circle_area:.2f}")
    print(f"Circumference of the circle is: {circle_circumference:.2f}")
