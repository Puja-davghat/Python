from  functools import reduce
ProductElement = lambda a,b  : a * b

def main():
    iSize = int(input("Enter the number of elements :"))
    data = []

    print("Enter the list number :- ")
    for i in range(iSize):
        no = int( input(" "))
        data.append(no)
        
    Result =reduce(ProductElement,data)
    
    print("Input data : ", data)
    
    print("Product of all  Number in list is  :- ",Result)

if __name__ =="__main__":
    main()