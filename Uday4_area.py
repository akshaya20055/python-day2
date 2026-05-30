def circle_area(radius):
    return 3.14 * radius * radius

def rectangle_area(length, width):
    return length * width

def triangle_area(base, height):
    return 0.5 * base * height


print("1. Circle")
print("2. Rectangle")
print("3. Triangle")

choice = input("Choose shape: ")

if choice == "1":
    radius = float(input("Enter radius: "))
    print("Area =", circle_area(radius))

elif choice == "2":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    print("Area =", rectangle_area(length, width))

elif choice == "3":
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))
    print("Area =", triangle_area(base, height))

else:
    print("Invalid Choice")