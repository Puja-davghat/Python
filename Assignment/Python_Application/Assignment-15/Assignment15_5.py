from  functools import reduce
Maximum = lambda A, B  : A if A > B else B

def main():
    iSize = int(input("Enter the number of elements :"))
    data = []
    
    print("Enter the list number :- ")
    for i in range(iSize):
        no = int( input(" "))
        data.append(no)
        
    Result =reduce(Maximum,data)
    
    print("Input data : ", data)
    print("Maximum  Number in list is  :- ",Result)

if __name__ =="__main__":
    main()