def DisplayTable(iNo):
  for i in range(1,11):
          print(iNo * i)
           
    

def main():
    iValue = int(input("Enter the Number:"))

    DisplayTable(iValue)

    
if __name__ == "__main__":
    main()