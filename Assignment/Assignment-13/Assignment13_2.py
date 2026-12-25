def Circle_Area(fRadius):
    PI = 3.14159
    fArea = PI * fRadius * fRadius
    print("Area of Circle is:", round(fArea, 2))

def main():
    fRad = float(input("Enter radius of circle: "))
    Circle_Area(fRad)

if __name__ == "__main__":
    main()
