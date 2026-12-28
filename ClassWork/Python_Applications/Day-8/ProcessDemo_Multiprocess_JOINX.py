#_multiprocessing
import multiprocessing
import os

def SumEven():
    print("SumEven process Started with PID : ",os.getpid())
    print("PID  of Parent  of SumEven is :",os.getppid())

def SumOdd():
    print("SumOdd process Started with PID : ",os.getpid())
    print("PID  of Parent  of SumOdd is :",os.getppid())

def main():
    print("Main Process Stared With PID :.",os.getpid())
    print("PID of parent process of main process :",os.getppid())
   
    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    
    print("Main Process Terminated.")

if __name__ == "__main__":
    main()
