def CubeOfNumber(iNo):
    Ans = iNo * iNo * iNo
    print("Cube of Numer is :-",Ans)

def main():
    iValue = int(input("Enter the Number :"))

    Result = CubeOfNumber(iValue)

if __name__ == "__main__":
    main()