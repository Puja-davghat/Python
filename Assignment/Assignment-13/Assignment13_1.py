def Rectangle_Area(fLength, fWidth):
    fArea = fLength * fWidth
    print("Area of Rectangle is:", fArea)

def main():
    fLen = float(input("Enter length of rectangle: "))
    fWid = float(input("Enter width of rectangle: "))
    Rectangle_Area(fLen, fWid)

if __name__ == "__main__":
    main()
