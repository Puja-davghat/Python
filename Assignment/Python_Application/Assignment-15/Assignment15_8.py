
Divisible = lambda no  : no % 3 == 0 and no % 5 == 0 

def main():
    iSize = int(input("Enter the number of elements :"))
    data = []
    
    print("Enter the list number :- ")
    for i in range(iSize):
        no = int( input(" "))
        data.append(no)
        
    Result =list(filter(Divisible,data))
    
    print("Input data : ", data)
    print("Divisible  by both 3 and 5 :- ",Result)

if __name__ =="__main__":
    main()