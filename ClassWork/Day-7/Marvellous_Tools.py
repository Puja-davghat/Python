
def filterX(Task,Elements):  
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


def ReduceX(Task, Elements):

    Ret = 0
    for no in Elements:
      Ret = Task(Ret,no)
    return Ret

