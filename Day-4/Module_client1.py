import Arithmetics

def main():
    Value1 = int(input("Enter first Number :"))
    Value2 =int(input("Enter Second Number :"))

    Ans= Arithmetics.Addition(Value1,Value2)
    print("Addision is :",Ans)

    Result= Arithmetics.Substraction(Value1,Value2)
    print("Subtarction  is :",Result)

if __name__ == "__main__":
    main()

