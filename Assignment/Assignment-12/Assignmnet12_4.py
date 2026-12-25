def Display(iNo):
    for i in range(1, iNo + 1):
        print(i, end=" ")

def main():
    iValue = int(input("Enter the number: "))
    Display(iValue)

if __name__ == "__main__":
    main()
