#Loops: Print multiplication tables. 
a = int(input("Enter a value: "))
print(a)

endingNumber = int(input("Ending Number: "))
print(endingNumber)
print("Multiple of", a)

for i in range(1, endingNumber+1) :
    print(a, "x", i, "=", a * i) 

#Printing 1 to 100
for i in range(1, 101) :
    print(i)

#Printing sum 1 to 100
total = 0
for i in range(1, 101) :
    total+=i
print("Sum:", total)

#print all even numbers
for i in range(2, 101, 2) :
    print(i)

#print all odd numbers
for i in range(1, 101, 2) :
    print(i)

#calculate a factorial of a number
factorial = 1
for i in range(a, 0, -1) :
    factorial*=i
print("Factorial:", factorial)
