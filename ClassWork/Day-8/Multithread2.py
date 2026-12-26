#Parallel Processing

import threading

def Add(a,b):
    Ans = a +b
    print("Addition is :",Ans)

def Sub(a,b):
    ANs = a-b
    print("Subtraction  is :",ANs)

def main():
    print("Main Thread Started.")

    t1 = threading.Thread(target=Add,args=(11,10,))
    t2 = threading.Thread(target=Sub,args=(11,10,))# not show add n sub cause not start thred

    print("Main Thread Terminated.")

if __name__== "__main__": 
  main()