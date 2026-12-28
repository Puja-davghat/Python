def DisplayFactorial(iNo):
    fact = 1
    for i in range(1, iNo + 1):
        fact = fact*i

    return fact

def main():
    iValue = int(input("Enter the Number:-"))

    result = DisplayFactorial(iValue)

    print("Factorial of Number is :",result)

if __name__ == "__main__":
    main()