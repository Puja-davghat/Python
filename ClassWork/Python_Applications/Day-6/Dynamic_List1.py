def main():
    Data =[]
    
    Size = int(input("Enter Number of Element: "))

    print("Please Enter the Elements: ")

    for  i in range(Size):
        No = int(input())
        Data.append(No)

    print("User entered data : ",Data)

if(__name__) == "__main__":
    main()