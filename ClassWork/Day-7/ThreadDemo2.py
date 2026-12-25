import threading

def Demo():
  print("Inside Demo: ",threading.get_ident())

def main():
    print("Inside main: ",threading.get_ident())
    Demo()
     
if __name__ == "__main__":
    main()


    #Inside main:  16872
     #Inside Demo:  16872