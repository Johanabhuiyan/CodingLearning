f = open("/home/samad/Downloads/johanaread1.txt")
print(f.read())
f.close()
num1 = 10
num2 = 20
add = num1 + num2
print("The sum of", num1, "and", num2, "is:", add)
subtract = num1 - num2
print("The difference of", num1, "and", num2, "is:", subtract)
multiply = num1 * num2
print("The product of", num1, "and", num2, "is:", multiply)
divide = num1 / num2
print("The quotient of", num1, "and", num2, "is:", divide)
with open("/home/samad/Downloads/johanaread1.txt", "a") as f:
  f.write("Now the file has more content!")
  f.write("To show Didi is a good boy")
a = open("/home/samad/Downloads/johanaread1.txt")
with open("/home/samad/Downloads/johanaread1.txt") as f:
  print(f.read())
f.close()   