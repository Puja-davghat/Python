def Display_Grade(iMarks):
    if iMarks < 0 or iMarks > 100:
        print("Invalid Marks")
    elif iMarks >= 75:
        print("Distinction")
    elif iMarks >= 60:
        print("First Class")
    elif iMarks >= 50:
        print("Second Class")
    else:
        print("Fail")

def main():
    iValue = int(input("Enter marks: "))
    Display_Grade(iValue)

if __name__ == "__main__":
    main()
