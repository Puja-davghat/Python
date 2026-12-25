def ChkPrime(iNo):
    for i in range(2,(iNo//2)+1):
        if iNo % i == 0 :
          return False    
            
    return True
          
             
def main():
    iValue = int(input("Enter the number:"))

    Result =  ChkPrime(iValue)

    if Result == True:
        print("It is prime Number")
    else:
        print("It is Not Prime Number")

if __name__ == "__main__":
    main()
           