CountEven = lambda No  : (No% 2 == 0)

def main():
    iSize = int(input("Enter the number of elements :"))
    data = []
    
    print("Enter the list number :- ")
    for i in range(iSize):
        no = int( input(" "))
        data.append(no)
    
    Result =list(filter(CountEven,data))
    
    print("Input data : ", data)
    
    print("Count of Even Number in list is  :- ",len(Result))

if __name__ =="__main__":
    main()



    