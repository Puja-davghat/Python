def SquareNumber(iNo):
  Ans = iNo * iNo
  print("Square Of Numer is: ",Ans)
   
def main():
  iValue =int(input("Enter the Number : "))

  Result = SquareNumber(iValue)
    
if __name__ =="__main__":
  main()