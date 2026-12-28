def Display_Binary(iNo):
    if iNo == 0:
        print("Binary equivalent: 0")
        return

    sBinary = ""
    iTemp = iNo
    while iTemp > 0:
        iRem = iTemp % 2
        sBinary = str(iRem) + sBinary
        iTemp = iTemp // 2

    print("Binary equivalent:", sBinary)

def main():
    iValue = int(input("Enter the number: "))
    Display_Binary(iValue)

if __name__ == "__main__":
    main()
