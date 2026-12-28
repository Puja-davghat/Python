def ChkVowel(Cvalue):
    if len(Cvalue) != 1:
        return False
    
    if Cvalue  in " aeiouAEIOU":
        return True

    return False

def main():
    iValue = input("Enter the Character:-")

    result = ChkVowel(iValue)

    if result == True:
     print ("It is Vowel .")

    else:
        print ("It is Not Vowel .")

if __name__ == "__main__":
    main()