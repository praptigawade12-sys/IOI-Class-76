'''10. Calculate the area of a circle.
11. Calculate the area of a rectangle.
12. Calculate the area of a triangle.'''

def triangle_area():
    b = int(input("Enter base value (in cm):"))
    h = int(input("Enter height/altitude value (in cm):"))
    return ((b*h)/2)

def rectangle_area():
    l = int(input("Enter length value (in cm):"))
    b = int(input("Enter breath/width value (in cm):"))
    return (l*b)

def circle_area():
    r = int(input("Enter radius value (in cm):"))
    return((22/7)*(r**2))

print("--- Area Calculater ---")
print("Choose the shape:")
print("1)Triangle")
print("2)Rectangle")
print("3)Circle")
c = int(input("Enter you choice(1/2/3):"))

if c == 1:
    print(triangle_area())
elif c == 2:
    print(rectangle_area())
elif c == 3:
    print(circle_area())
else:
    print("Invalid Input")