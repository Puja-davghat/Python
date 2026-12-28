def Arithmetic(iNo1, iNo2):
    print("Addition:", iNo1 + iNo2)
    print("Subtraction:", iNo1 - iNo2)
    print("Multiplication:", iNo1 * iNo2)
    if iNo2 != 0:
        print("Division:", iNo1 / iNo2)
    else:
        print("Division: Cannot divide by zero")

def main():
    iValue1 = int(input("Enter first number: "))
    iValue2 = int(input("Enter second number: "))
    Arithmetic(iValue1, iValue2)

if __name__ == "__main__":
    main()
