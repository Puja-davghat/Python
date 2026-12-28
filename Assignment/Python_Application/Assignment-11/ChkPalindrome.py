def CheckPalindrome(iNo):
    iRev  = 0
    iTemp = 0

    iTemp = iNo
    if(iNo < 0):
        iNo = -iNo

    while iNo != 0:
        iDigit = iNo % 10
        iRev = (iRev *10) +iDigit
        iNo = iNo // 10
    
    if iRev == iTemp :
           return True
    else:
           return False
            
        
    
def main():
    
        iValue = int(input("Enter the Number:- "))
    
        result = CheckPalindrome(iValue)
       
        if result == True:
           print("It is Palindrome.") 
        else:
           print("It is Not Palindrome.") 
    
if __name__ == "__main__":
     main()
    
    