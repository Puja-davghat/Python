def DisplaySum(iNo):
    Sum = 0
    for i in range (1, iNo + 1 ):
        Sum = Sum + i
    return Sum
def main():
    iValue = int(input("Enter the Numer:-"))

    result = DisplaySum(iValue)

    print("Sum is :-",result)


if __name__ == "__main__":
    main()
 