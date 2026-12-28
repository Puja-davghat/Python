def DisplayCount(iNo):
    iDigit = 0
    iCount = 0
    if(iNo < 0):
        iNo = -iNo
    while iNo != 0:
        iDigit = iNo % 10

        iNo = iNo// 10 
        iCount= iCount + 1

    return iCount

  

def main():
    iValue = int(input("Enter the Number:"))

    Result = DisplayCount(iValue)

    print(Result)

if __name__ == "__main__":
    main()