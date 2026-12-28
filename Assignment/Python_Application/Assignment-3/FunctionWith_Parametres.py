"""
# Funtion name : Division
# Description  : display division using function with parameters.
# Input        : int
# Output       : int
# Author       : Puja Ani Davghat
# Date         : 21/12/2026
"""

def Division( iNo1,  iNo2):
    Ans = iNo1 / iNo2

    return Ans

def main():
    iValue1 = int(input("Enter the number 1 :"))
    iValue2 = int(input("Enter the number 2 :"))

    Result = Division(iValue1,iValue2)

    print("Division is :", Result)

if __name__ == "__main__":
    main()