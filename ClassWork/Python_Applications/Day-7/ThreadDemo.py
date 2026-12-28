import threading

def main():
    print("Inside Main: ",threading.get_ident())  #Inside Main:  11008

if __name__ == "__main__":
    main()