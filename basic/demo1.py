print("hello")
name= "padurang"
age =23
mindset=True
age =24
a,b,c=10,20,40
y=x=d=90

print(name,age,c,y)
print(type(d))
s = "hello"
s = s + " world"
print(s)
z = complex(3, 4)
print(z)
a= complex(10,78)
print(a)

# list
number=[2,3,4,5,6]
number.append(8)
print(number)

touple1=(1,2,3,4,5)
print(touple1)
touple2=("p","s","e","o")

print(touple2[3])



for i in range(3,6):
    print(i)

students ={
        "name": "Pandurang",
        "age": 23,
        "Mindset": False
 }
print(students)
print(students["name"])

for i in range(1,10):
    if i==4:
        break
    print(i)

def add(a, b):

    return a + b

print(add.__doc__)

def add(a, b):
    print(a + b)

def add2(a, b):
    return a + b
def sub(a,b):
    return a-b

result = add2(5, 3)
result2 =sub(8,4)

print("Using print function:")
add(5, 3)
sub(8, 4)

print("Using return:")
print(result)
print(result2)

def factorial(n):
    if n == 0:      # Base condition
        return 1
    return n * factorial(n - 1)

print(factorial(5))
import sys

lst = [1, 2, 3]
tup = (1, 2, 3)

print(sys.getsizeof(lst))
print(sys.getsizeof(tup))

# file = open("C:/Users/pandu/OneDrive/Documents/code.pdf", "rb")
# content = file.read()
# print(content)
# file.close()

# import os

# file_path = r"C:\Users\pandu\OneDrive\Documents\code.pdf"
# os.startfile(file_path)



people= 100
print(sys.getsizeof(people))

import re

email = "test@gmail.com"

pattern = r"\w+@\w+\.\w+"

if re.match(pattern, email):
    print("Valid Email")

    ##################################
    text = input("Enter a string: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


    text = input("Enter a string: ")

if text.isdigit():
    print("Only digits")
else:
    print("Not only digits")

    text = input("Enter a string: ")

max_char = ""
max_count = 0

for ch in text:
    count = text.count(ch)
    if count > max_count:
        max_count = count
        max_char = ch

print("Most frequent:", max_char)

##############################################################3

sentence = input("Enter sentence: ")
word = input("Enter word to count: ")

count = sentence.count(word)
print("Occurrences:", count)


##############################################################33
sentence = input("Enter sentence: ")
words = sentence.split()

result = ""
for w in words:
    result += w[0].upper() + w[1:] + " "

print(result.strip())

