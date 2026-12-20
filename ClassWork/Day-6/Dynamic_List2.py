def Summation(Values):
    print("Values from summation function :", Values)


def main():
    Data =[]
    
    Size = int(input("Enter Number of Element: "))

    print("Please Enter the Elements: ")

    for  i in range(Size):
        No = int(input())
        Data.append(No)

    Summation(Data)

if(__name__) == "__main__":
    main()