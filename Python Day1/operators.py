#Operators: Create a simple calculator.
a = int(input("Enter value: "))
print(a)
b = int(input("Enter value: "))
print(b)

#Arithmetic Operator
add = (a+b)
print("Addition:", add)
sub = (a-b)
print("Subtraction:", sub)
mul = (a*b)
print("Multiplication:", mul)
div = (a/b)
print("Division:", div)
modulus = (a%b)
print("Modulus:", modulus)
exponent = (a**b)
print("Exponentiation:", exponent)

#Comparison Operator
greater_equalto = (a >= b)
print("Greater or Equalto: ", greater_equalto)
greater = (a > b)
print("Greater:", greater)
lesser = (a < b)
print("Lesser:", lesser)
equalto = (a == b)
print("Equal To:", equalto)

#Logical Operator
AND = (a<5 and b<10)
print("AND:", AND)
NOT = not(a<5 and b<10)
print("NOT:", NOT)
age = int(input("Person's age: "))
print("Age:", age)
trueAge = (age>=18 and age<=60)
print("TrueAge:", trueAge)

#Identity Operator
x=["Apple", "Banana"]  #refers to a list of objects.
y=["Apple", "Banana"] #Even though x and y contains same objects, python will, 
                     #create 2 different list
z=x                    #This makes, z refer to the same object from same memory
print("X is Z:", x is z) #Refers to the same memory of the same object
print("X is Y:", x is y)
print("X is equal to Y:", x==y) # refers to the same object from list

#Membership Operator
text = "Sanjana Gowda"
print("Is there:", "G" in text)
print("Is there:", "Sanj" in text)
print("Is there:", "h" not in text)

#Bitwise Operator
AND1 = (a & b)
print("AND1:", AND1)
XOR = (a ^ b)
print("XOR:", XOR)
leftShift = (a<<2)
print("Left Shift:", leftShift)
rightShift = (b>>2)
print("Right Shift:", rightShift)

#Assignment Operator
a&=3
print("A:", a)
b^=3
print("B:", b)
