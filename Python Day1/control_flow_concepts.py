#continue statement
#Program 1 – Print numbers except multiples of 3
for i in range(1, 21):
    if(i%3 == 0):
        continue
    print(i)

#Program 2 – Skip even numbers
i = 0
while i < 30:
    i+=1
    if(i%2 == 0):
        continue
    print(i)

#Pass Statement
#Program 1 – Identify even and odd numbers
a = int(input("Enter a number: "))
print(a)

if(a%2 == 0):
    pass
else:
    print("Odd number")
print("Program completed")

#Program 2 – Pass inside a loop
for i in range(1, 11):
    if(i == 5):
        pass
    print(i)

#Program 3 – Pass as a placeholder
b = int(input("Enter a number: "))
print(b)
if(b < 0):
    pass
elif(b > 0):
    print("Positive number")
else:
    print("Zero")

#Nested if Statements
#Program 1 – Login validation
userName = input("Enter username:")
password = input("Enter password:")
if(userName == "admin"):
    if(password == "python123"):
        print("Login successful")
    else:
        print("Incorrect password")
else:
    print("Incorrect UserName")

#Program 2 – Student grade eligibility
marks = int(input("Enter Marks: "))
if(marks >= 35):
    if(marks >= 75):
        print("Distinction")
    else:
        print("Pass")
else:
    print("Fail")

#Program 3 – ATM withdrawal validation
balance = 10000
print("Balance:", balance)
withdrawal = int(input("Enter amount to withdraw: "))
if( withdrawal > 0):
    if(withdrawal <= balance):
        print("Withdrawal Successful")
        remaining_balance = balance - withdrawal
        print("Reamining Balance:", remaining_balance)
    else:
        print("Insufficient balance")
else:
    print("Invalid withdrawal amount")

#Match Case statements
#Program 1 – Day of the week
day_number = int(input("Enter a day: "))
match day_number:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")

#Program 2 – Simple calculator
c = int(input("Enter a number: "))
d = int(input("Enter another number: "))
operator = input("Enter an operator: ")
match operator:
    case "+":
        result = c + d
        print(result)
    case "-":
        result = c - d
        print(result)
    case "*":
        result = c * d
        print(result)
    case "/":
        if d != 0:
         result = c / d
         print(result)
        else:
            print("Cannot divide by Zero")
    case _:
        print("Invalid Operator")

#Program 3: Mini menu application
userChoice = input("Enter user choice: ")
balance = 10000
match userChoice:
    case "checkBalance":
        print("Balance:", balance)
    case "depositMoney":
        depositAmount = int(input("Enter deposit amount: "))
        if depositAmount > 0:
            balance = balance + depositAmount
            print("Updated Balance:", balance)
        else:
            print("Invalid Deposit Amount")
    case "withdrawMoney":
        withdrawAmount = int(input("Enter Withdrawal Amount: "))
        if withdrawAmount > 0:
            if withdrawAmount <= balance:
                balance = balance - withdrawAmount
                print("updated Balances:", balance)
            else:
                print("Insufficient Balance")
        else:
            print("Invalid Withdrawal Amount")
    case "exit":
        print("Thank You")
    case _:
        print("Invalid Choice")

#shorthand if
#Program 1 – Positive or Negative
e = int(input("Enter a number: "))
if e > 0 : print("Positive Number")

#shorthand if-else(Ternary Operator)
#Program 1 – Even or Odd
f = int(input("Enter a number: "))
result = "Even number" if f % 2 == 0 else "Odd number"
print(result)

#Program 2
g = int(input("Enter a number: "))
result = "Positive number" if g > 0 else "Negative number" if g < 0 else "Zero"
print(result)