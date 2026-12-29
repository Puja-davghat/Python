from  functools import reduce
Addition = lambda A, B  : A + B

def main():
    iSize = int(input("Enter the number of elements :"))
    data = []
    
    print("Enter the list number :- ")
    for i in range(iSize):
        no = int( input(" "))
        data.append(no)
        
    Result =reduce(Addition,data)
    
    print("Input data : ", data)
    print("Addition of Number list is  :- ",Result)

if __name__ =="__main__":
    main()