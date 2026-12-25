import psutil
import platform


print("Processor :",platform.processor())   #Processor : Intel64 Family 6 Model 78 Stepping 3, GenuineIntel

print("Architecture :",platform.machine())   #Architecture : AMD64

print("Physical cores",psutil.cpu_count(logical=False))  #Physical cores 2

print("Logical cores",psutil.cpu_count(logical=True))  #Logical cores 4



