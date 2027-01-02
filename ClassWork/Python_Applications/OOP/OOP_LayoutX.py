class Arthematic:
    def Addition(self,No1,No2):
        return No1 + No2

    def Substraction(self,No1,No2):
        return No1 - No2
    
    
def main():
  obj = Arthematic()

  print( obj.Addition(11,10))   #issue resloved
  print(obj.Substraction(11,10)) #issue  resloved


if __name__ == "__main__":
    main()
