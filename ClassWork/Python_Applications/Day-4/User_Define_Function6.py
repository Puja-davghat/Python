
def Addition(No1,No2):
      Result = 0   #local variable
      Result = No1 + No2
      return Result

def main():
    Value1 = int(input("Enter first Number :"))
    Value2 =int(input("Enter Second Number :"))

    Sum = Addition(Value1,Value2)
    print("Addision is :",Sum)

if __name__ == "__main__":
    main()

# execute the file sequence is 14 ,15,7,8,,9,10,1,2,3,4,5,10,11,12,stop