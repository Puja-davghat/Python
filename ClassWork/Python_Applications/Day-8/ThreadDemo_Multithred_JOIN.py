#multithreding
import time
import threading

def SumEven(No):
    Sum = 0
    
    print("SumEven Thread Started")

    for i in range(2,No,2):
        Sum = Sum + i

    print("Sum of even elements : ",Sum)

def SumOdd(No):
    Sum = 0

    print("SumOdd Thread Started")

    for i in range(1,No,2):
        Sum = Sum + i

    print("Sum of odd elements : ",Sum)

def main():

    print("Main Thread Stared.")
    start_time = time.perf_counter() #staring time

    t1 = threading.Thread(target=SumEven,args=(900000,))
    t2 = threading.Thread(target=SumOdd,args=(900000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    end_time = time.perf_counter() 


    print(f"Time required : {end_time-start_time:.4f}")  #.4f f-> is fixe digit ans print(F )-> is formated keyworrd
    print("Main Thread Terminated.")

if __name__ == "__main__":
    main()

    #we cant predict seuqunce of executed thred first 