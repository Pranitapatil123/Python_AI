#numeric datatypes
#int. float, complex
#type inference
from operator import truediv

num1 = 10
num2 : int = 23

print(num1)
print(num2)
print(type(num1))
print(type(num2))

numberThree : float =34.09
print(numberThree)
print(type(numberThree))

strr = "Pranita"
print(strr)
print(type(strr))

print(num1, num2, numberThree, strr)

#type casting of num1
n = float(num1)
print(n)

#complex
equ1 = 13 + 10j
print(equ1)
print(type(equ1))

#bool
x = True
y = False
print(x)
print(y)
print(type(x))
print(type(y))

#Sequences in Python
name = "bitcode"
print(name)

name1 = "Pune"
print(name1)

print(type(name1))

print(name[0])
print(name[1 : 5])
print(name[0 : 6])
print(name[0:5:2]) #start:stop:steps