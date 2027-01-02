class Demo:
    def __init__(self):
        print("Inside Constructor.") 

    def __del__(self):
         print("Inside Destructor.")

def main():
    print("Inside main.")
    obj= Demo()
    del obj
    print("End of Main")

if __name__ == "__main__":
    main()
