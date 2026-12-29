#Conditions: Check whether a number is positive, negative or zero.
a = int(input("Enter a value: "))
print(a)
b = int(input("Enter a value: "))
print(b)
c = int(input("Enter a value: "))
print(c)

if(a>0):
    print(a, "is a Positive number.")
 
elif(a<0):
    print(a, "is a Negative number.")
else:
    print("It is a Zero.")

#check whether the number is even or odd
if(a%2==0):
    print(a, "is a Even number.")
else:
    print(a, "is a Odd number.")

#find the greatest of two
if a>b :
    print("a is the greatest.")
elif b>a :
    print("b is the greatest.")
else:
    print("Both are equal")

#eligible to vote
age = int(input("Enter a age: "))
print("Age:", age)

if age>=18 :
    print("You are Eligible to Vote!!")
else :
    print("You are under age to Vote!!")

#greatest among 3 (Note: need to learn equal value edge case)
if a > b and a > c :
    print(a, "is the greatest.")    
elif b > a and b > c :
    print(b, "is the greatest.")
elif a == b and b == c :
    print("All are equal.")
else :
    print(c, "is the greatest.")

#smallest among 3 (Note: need to learn equal value edge case)
if a < b and a < c :
    print(a, "is the smallest.")
elif b < a and b < c :
    print(b, "is the smallest.")
elif a == b and b == c :
    print("All are equal.")
else :
    print(c, "is the smallest.")