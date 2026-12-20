def Summation(values):
     Sum = 0       
     for x in values:
       Sum = Sum + x
    
     print("Summation is :", Sum)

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