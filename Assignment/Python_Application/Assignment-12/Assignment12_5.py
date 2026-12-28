def Display_Reverse(iNo):
    for i in range(iNo, 0, -1):
        print(i, end=" ")

def main():
    iValue = int(input("Enter the number: "))
    Display_Reverse(iValue)

if __name__ == "__main__":
    main()
