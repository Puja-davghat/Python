from  functools import reduce
Minimum = lambda A, B  : A if A < B else B

def main():
    iSize = int(input("Enter the number of elements :"))
    data = []
    
    print("Enter the list number :- ")
    for i in range(iSize):
        no = int( input(" "))
        data.append(no)
        
    Result =reduce(Minimum,data)
    
    print("Input data : ", data)
    print("Minimum  Number in list is  :- ",Result)

if __name__ =="__main__":
    main()