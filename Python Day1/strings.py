# Strings
name = "Sanjana R"
city = "Bengaluru"
age = "24"

#Printing Strings
print("Name: ",name)
print("City: ",city)
print("Age: ",age)

#getting the type
print(type(name))
print(type(city))
print(type(age))

#Indexing - Positive and negative
word = "Programming"
print(word[0]) #first character
print(word[2]) #third character
print(word[-1]) #last character
print(word[-2]) #second-last character

#Slicing
#[start:end] --> ending index is excluded
print(word[0:3])
print(word[3:7])
print(word[7:11])
print(word[0:])

#Slicing with Step
#[start:end:step] --> Step represent the how many positions Python moves forward each time.
print(word[::2])
print(word[::3])
print(word[::-1])
print(word[::-2])

#String Methods
#upper() --> CONVERTS TO UPPERCASE
text = "  python is intresting  "
print(text.upper())

#lower() --> converts to lowercase
print(text.lower())

#capitalize() --> Capitalizes first characater
print(text.capitalize())

#title() --> Captilizes First Letter Of Each Word In Sentence
print(text.title())

#strip() --> Removes leading and trailing whitespaces
print(text.strip())

#replace() --> Replaces particular word from a sentences to given word
print(text.replace("intresting", "powerful"))

#find() --> finds the position of the word and returns first letters index
texts = "Python is interesting and Python is powerful"
print(texts.find("powerful"))

#count() --> finds the no. of times a letter or word arrived in a sentence and returns the count
print(texts.count("Python"))

#startswith() --> checks whether sentence starts with particular word or not
print(texts.startswith("Python"))

#endswith() --> checks whether sentence ends with particular word or not
print(texts.endswith("powerful"))

#split() --> this converts sentences to List
print(texts.split())

#join() --> Joins the list as sentence
words = ("I", "love", "Python")
print("-".join(words))

#isalpha() --> checks whether a word is only alphabet or not
a = "Sanjana"
print(a.isalpha())

#isnumeric() --> checks whether a word is only digits(numbers) or not
#isdigit()
b = "12345"
print(b.isnumeric())

#isalnum() --> checks whether a words is only alphabet and digits
c = "Sanjana123"
print(c.isalnum())

d = "Sanjana@123"
print(d.isalnum())

#isspace() --> checks whether it is only whitespaces or not
e = "   "
print(e.isspace())

#isupper() --> checks whether a word is only UPPERCASE or not
f = "PYTHON"
print(f.isupper())

#islower() --> checks whether a word is only lowercase or not
g = "python"
print(g.islower())

#f-strings
print(f"My name is {name}.")
print(f"I live in {city}.")
print(f"I am {age} years old.")

#f-strings with expressions
salary = 26246

print(f"My monthly salary is {salary}.")
print(f"My yearly salary is {salary*12}.")
print(f"After 5 years, I will be {int(age) + 5} years old.")

#formatting numbers with f-strings
price = 1250.567
print(f"Price:{price:.2f}") #2 decimal places
print(f"Price:{price:.1f}") #1 decimal places
print(f"Price:{price:.0f}") #No decimal places

#Thousands seperator in f-strings
salaries = 1250000.567
print(f"Salary:{salaries:,}")
print(f"Salary:{salaries:,.2f}")