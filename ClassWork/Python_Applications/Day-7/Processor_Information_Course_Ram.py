import psutil
import platform


print("Processor :",platform.processor())   #Processor : Intel64 Family 6 Model 78 Stepping 3, GenuineIntel

print("Architecture :",platform.machine())   #Architecture : AMD64

print("Physical cores",psutil.cpu_count(logical=False))  #Physical cores 2

print("Logical cores",psutil.cpu_count(logical=True))  #Logical cores 4


RAM = psutil.virtual_memory()
print("Total RAM : ",RAM.total / (1024 ** 3),"GB") #Total RAM :  7.894100189208984 GB

HDD = psutil.disk_usage("/")
print("Total Disk Size :",HDD.total //(1024 ** 3),"GB")
print("Used  Disk Size :",HDD.used //(1024 ** 3),"GB")
print("Free Disk Size :",HDD.free //(1024 ** 3),"GB")

#Total Disk Size : 260 GB
#Used  Disk Size : 126 GB
#Free Disk Size : 134 GB







