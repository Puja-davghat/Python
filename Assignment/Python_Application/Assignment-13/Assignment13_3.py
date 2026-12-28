def ChkPerfect(iNo):
    if iNo <= 0:
        print("Not a Perfect Number")
        return

    iSum = 0
    for i in range(1, (iNo // 2) + 1):
        if iNo % i == 0:
            iSum += i

    if iSum == iNo:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

def main():
    iValue = int(input("Enter the number: "))
    ChkPerfect(iValue)

if __name__ == "__main__":
    main()
