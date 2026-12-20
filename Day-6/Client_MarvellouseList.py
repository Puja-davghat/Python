import Marvelleous_List 
def main():
    Data =[]
    
    Size = int(input("Enter Number of Element: "))

    print("Please Enter the Elements: ")

    for  i in range(Size):
        No = int(input())
        Data.append(No)

        Ans = Marvelleous_List.Summation(Data)

    print("Summation is :", Ans)

if(__name__) == "__main__":
    main()