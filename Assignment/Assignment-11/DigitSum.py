def DigitSum(iNo):
    iDigit = 0
    
    iSum = 0
    if(iNo < 0):
        iNo = -iNo
    while iNo != 0:
        iDigit = iNo % 10
        iSum = iSum + iDigit
        iNo = iNo // 10 
         
    return iSum


def main():
    iValue = int(input("Enter the Number:"))

    Result = DigitSum(iValue)

    print(Result)

if __name__ == "__main__":
    main()