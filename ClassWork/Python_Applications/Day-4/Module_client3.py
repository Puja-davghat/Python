from Arithmetics import Addition,Substraction

def main():
    Value1 = int(input("Enter first Number :"))
    Value2 =int(input("Enter Second Number :"))

    Ans= Addition(Value1,Value2)
    print("Addision is :",Ans)

    Result=Substraction(Value1,Value2)
    print("Subtarction  is :",Result)

if __name__ == "__main__":
    main()

