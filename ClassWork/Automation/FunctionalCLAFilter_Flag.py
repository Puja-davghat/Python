import sys 

def main():
    if(len(sys.argv )== 1):
        print("Unable to proceceed")
        print("use --h for getting help")
        print("use --U for getting usage of automation Script")
        return 
    
    if(len(sys.argv) != 3):
        print("Invalid No of Arguments")
        return
    
    No1 = int(sys.argv[1])
    
    No2 = int(sys.argv[2])

    Ans = No1 / No2
    
    print("Division is : ",Ans)

if __name__ == "__main__":
    main()




