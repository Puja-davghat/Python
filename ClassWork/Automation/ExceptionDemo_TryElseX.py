def main():
    Ans = 0
    try:
        print("Enter First Number :")
        No1 = int(input())

        print("Enter Second Number :")
        No2 = int(input())

        Ans = No1 / No2
    except ZeroDivisionError:
        print("unable to divide by zero.")

    except ValueError:
        print("unable to divide with non integer")

    else:
        print("Division is : ",Ans)

if __name__ == "__main__":
    main()