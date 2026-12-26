#serial Processing

def Add(a,b):
    Ans = a +b
    print("Addition is :",Ans)

def Sub(a,b):
    ANs = a-b
    print("Subtraction  is :",ANs)

def main():
    print("Main Thread Started.")

    Add(11,10)
    Sub(11,10)
    

    print("Main Thread Terminated.")

if __name__== "__main__": 
  main()