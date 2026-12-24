def CheckPalindrome(iNo):
    iRev  = 0
    if(iNo < 0):
        iNo = -iNo

    while iNo != 0:
        iDigit = iNo % 10
        iRev = (iRev *10) +iDigit
        iNo = iNo // 10
    
    r
            
        
    
def main():
    
        iValue = int(input("Enter the Number:- "))
    
        result = CheckPalindrome(iValue)
    
        print(result) 
    
if __name__ == "__main__":
     main()
    
    