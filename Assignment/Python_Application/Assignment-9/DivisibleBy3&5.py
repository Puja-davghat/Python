  
def main():
    iValue = int(input("Enter the Number :-"))

    if iValue % 3 == 0 and iValue % 5 == 0 :
        print("Number is  Divisible By  3 and 5.")

    elif iValue % 3 == 0:
        print("Number is Divisible By 3.")


    elif iValue % 5 == 0:
        print("Number is Divisible By 5.")

    else:
        print("Number is  Not Divisible By  3 and 5.")
   
    

if __name__ == "__main__":
    main()