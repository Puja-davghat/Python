import sys 

def main():
    if(len(sys.argv) == 1):
        print("Unable to proceceed")
        print("use --h for getting help")
        print("use --U for getting usage of automation Script")
        return 
    
    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv [1]== "--H"):
            print("for division enter two numbers seprated by space ")
            print(f"Example : python {sys.argv[0]} 21 7")
            return

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U" ):
             print(f"Usage : python {sys.argv[0]} 21 7")
             print("First Argument : Any integer")
             print("Second Argument : Any integer")
             return
            
        else:
            print("Invalid flag : use eithr --h or --u")
            return
        
    
    
    if(len(sys.argv) != 3):
        print("Invalid No of Arguments")
        return

    print("-"*41)
    print("------Marvellous Automation System-------")
    print("-"*41)
    
    No1 = int(sys.argv[1])
    
    No2 = int(sys.argv[2])

    Ans = No1 / No2
    
    print("            Division is : ",Ans)

    print("-"*41)
    print("-----------------Thank You---------------")
    print("-"*41)

if __name__ == "__main__":
    main()




