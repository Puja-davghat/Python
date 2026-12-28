def ChkGreter(iValue1, iValue2):
    if iValue1 > iValue2:
        return True
    else:
        return False
    
def main():
    iNo1 = int(input("Enter  First Number : "))
    iNo2 = int(input("Enter  First Number : "))

    Result = ChkGreter(iNo1,iNo2)

    if Result == True:
        print(iNo1,"is Greater Number")

    else:
        print(iNo2,"is Greater Number")

    

if __name__ == "__main__":
    main()