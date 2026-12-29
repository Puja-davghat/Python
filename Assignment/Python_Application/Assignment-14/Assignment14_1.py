Square  = lambda no : (no**2)

def main():
    data = []
    
    print("Enter the  number :- ")
    no = int( input(" "))
    data.append(no)

    Result =list(map(Square,data))

    print("Input data : ", data)
    print("Square  of Number is :- ",Result)

if __name__ =="__main__":
      main()