
String = lambda str  : len(str)> 5

def main():

    data= input("Enter  String :- ").split()
  
    Result =list(filter(String,data))
    
    print("Input data : ", data)
    
    print("String  greater  than length 5 in list is  :- ",Result)

if __name__ =="__main__":
    main()