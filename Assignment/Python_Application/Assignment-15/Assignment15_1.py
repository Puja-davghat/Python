Square  = lambda no : (no**2)

def main():
    iSize = int(input("Enter the number of elements :"))

    data = []
    
    print("Enter the list number :- ")
    
    for i in range(iSize):
        no = int( input(" "))
        data.append(no)
        
    Result =list(map(Square,data))

    print("Input data : ", data)
    print("Square Number list is :- ",Result)

if __name__ =="__main__":
      main()