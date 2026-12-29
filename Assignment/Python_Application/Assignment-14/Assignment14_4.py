min = lambda no1,no2:no1 if no1 < no2 else no2
        
def main():
    No1 = int(input("Enter first Number:"))
    No2 = int(input("Enter second Number:"))
    Ans = min(No1,No2)
    print("Minimum  of Number is :- ",Ans)

if __name__=="__main__":
    main()
    
    