"""
# Funtion name : Multplication
# Description  : accept two Number form user return their Multiplication
# Input        : int
# Output       : int
# Author       : Puja Ani Davghat
# Date         : 21/12/2026
"""
def Multplication( iNo1,  iNo2):
    Ans = iNo1 * iNo2
    return Ans

def main():
     iValue1 = int(input("Enter the First number : "))
     iValue2 = int(input("Enter the Second Number : "))
    
     Result = Multplication(iValue1,iValue2)

     print("Multiplication is : ", Result)

if __name__ == "__main__":
 main()