import random

#Multiplication table
a = int(input("Enter a value: "))
print(a)
endingNumber = int(input("Enter ending Number: "))
print(endingNumber)

i = 1
while i <= endingNumber :
    print(a, "X", i, "=", a*i)
    i+=1

#Printing 1 to 100
j = 1
while j < 101:
    print(j)
    j+=1

#Printing sum of 1 to 100
k = 1
total = 0
while k < 101:
    total+=k
    k+=1
print("Sum:", total)

#Printing all even numbers
l=2
while l <= 100:
    print(l)
    l+=2

#Printing all odd numbers
m = 1
while m <= 100:
    print(m)
    m+=2

#Factorial of number
n = int(input("Enter factorial value:"))
factorial = 1
while n > 0 :
    factorial*=n
    n-=1
print("Factorial:", factorial)

#Print numbers from 100 to 1 in reverse order.
o = int(input("Enter a value: "))
while o > 0:
    print(o)
    o-=1

#count how many digits are in number
p = int(input("Enter a number: "))
counter = 0
while p > 0:
    p//=10
    counter+=1
print("Total digits:", counter)

#Reverse a number
q = int(input("Enter a number: "))
reverse = 0
while q > 0:
    digit = q%10
    reverse = reverse*10+digit
    q//=10
print("Reversed number:", reverse)

#Keeping asking user until they enter 0
r = int(input("Enter a number: "))
while r >0 :
    r = int(input("Enter a number: "))

#Random number guessing game
computer = random.randint(1, 100)
user = 1
while user > 0:
    user = int(input("User number: "))
    if(user == computer):
        print("You've guessed correct number!!")
        break    #Breaks the loop - stops the loop after this iteration
    else:
        print("Number doesn't match")
        continue  # Skips the current iteration and continues with next

#Number guessing game – Level 2
computer_guessing = random.randint(1, 100)
user_guessing = 1
while user_guessing > 0:
    user_guessing = int(input("Enter User number: "))
    if user_guessing > computer_guessing:
        print("Too High!!")
    elif user_guessing < computer_guessing:
        print("Too Low!!")
    else:
        print("Correct Number!!")
        break


#Number guessing game – Level 3
computer_guessings = random.randint(1, 100)
counter = 0
while counter < 5:
    counter+=1
    user_guessings = int(input("Enter User number: "))
    if user_guessings > computer_guessings:
        print("Too High!!")
    elif user_guessings < computer_guessings:
        print("Too Low!!")
    elif( user_guessings == computer_guessings):
        print("Correct Number!!")
        break
if(counter == 5):
    print("Game Over!!")
