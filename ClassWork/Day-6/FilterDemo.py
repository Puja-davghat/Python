def CheckEven(No):
   return (No % 2 == 0)

def main():
   data = [1,2,3,4,5,6]

   print("Input Data :", data)

   FData = filter(CheckEven, data)

   print("Data After Filter:",FData)
   
if (__name__) == "__main__":
  main()