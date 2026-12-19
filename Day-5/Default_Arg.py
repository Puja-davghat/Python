def Area(Redius,PI):
    Result = None
    Result = PI * Redius * Redius
    return Result


def main():
    Ans = Area(10.5,3.14)
    print(Ans)

    Ans = Area(PI = 3.14,Redius = 10.5)
    print(Ans)


if(__name__) == "__main__":
    main()