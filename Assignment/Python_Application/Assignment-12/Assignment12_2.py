def Factorial(iNo):
    if iNo < 0:
        return "Invalid input (negative number)"
        
    if iNo < 0:
        iNo = -iNo

    for i in range(1, (iNo // 2) + 1):
        if iNo % i == 0:
            print(i)
def main():
    iValue = int(input("Enter the Number: "))
    Factorial(iValue)
   

if __name__ == "__main__":
    main()
