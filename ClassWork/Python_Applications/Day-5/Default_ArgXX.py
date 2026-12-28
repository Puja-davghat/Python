def Area(PI = 3.14,Redius): #Error //PVM confuse wich valuse used 
    Result = None
    Result = PI * Redius * Redius
    return Result


def main():
    Ans = Area(10.5)
    print(Ans)

    Ans = Area(10.5,7.5)
    print(Ans)

    Ans = Area(PI = 7.5, Redius = 10.5)
    print(Ans)


if(__name__) == "__main__":
    main()