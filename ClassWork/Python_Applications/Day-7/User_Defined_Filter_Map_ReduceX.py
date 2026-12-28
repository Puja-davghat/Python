CheckEven = lambda No  : (No% 2 == 0)
Addition = lambda A,B: A + B
Increment = lambda No: No + 1

#user define function filterX
def filterX(Task,Elements):  # task == checkeben value and data == Elements
    result = []
    for no in Elements:
        Ret = Task(no)

        if (Ret == True):
            result.append(no)
    
    return result



def Mapx(Task, Elements):
    result = []
    for no in Elements:
        Ret = Task(no)
        result.append(Ret)
        
    return result



#[3,5,7,9]
def ReduceX(Task, Elements):

    Ret = 0
    for no in Elements:
      Ret = Task(Ret,no)
    return Ret


def main():
    data = [1,2,3,4,5,6,7,8,9]
    print("Input Data : ",data)

    Fdata = list(filterX(CheckEven,data))

    print("Data After Filter: ",Fdata)  #2,4,6,8

    Mdata = list(Mapx(Increment, Fdata))

    print("Data After Map :", Mdata) #3,5,7,9

    Rdata = ReduceX(Addition,Mdata)

    print("data After Reduce : ",Rdata)  



if __name__ =="__main__":
    main()