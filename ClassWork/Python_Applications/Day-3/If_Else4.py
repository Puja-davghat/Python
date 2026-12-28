Age = int(input(("Enter your age is: ")))

if(Age >= 0 and Age <=10):
    print("Ticket Price is : FREE")

elif(Age >=11 and Age <= 40):
  print("Ticket Price is : 1000")

elif(Age >= 41 and Age <= 65):
   print("Ticket Price is : 700")

else:
 print("Ticket Price is : 500")
