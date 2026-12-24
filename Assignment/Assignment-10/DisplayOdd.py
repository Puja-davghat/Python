def DisplayOdd(iNo):
    for i in range(1, iNo + 1):
        if i % 2 != 0:
            print(i)

def main():
    iValue = int(input("Enter your Number:-"))

    DisplayOdd(iValue)

if __name__ == "__main__":
    main()
