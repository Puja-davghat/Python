Display = lambda no:no%5==0
        
def main():
    No = int(input("Enter Number:"))
    Ans = Display(No)
    print("  Number is Divisible by 5 :- ",Ans)

if __name__=="__main__":
    main()
    
    