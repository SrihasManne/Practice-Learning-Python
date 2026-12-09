a=5
b=6
print(a+b);

print(type(5));

#write a single line comment explaianing your code

print("Hello, everyone")

"""
multi line code
"""
# write a single line of code

print("Python is easy to write");

name = "Alice"
age = 15
print(name)
print(age)

num1 = 10
num2 = 20
sum = num1 + num2
print(sum)

a = 10
b = 3
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

x = 5
print(x == 5)
print(x != 5)
print(x > 3)
print(x < 3)

y = 10
print(x < 10 and y > 5)
print(x < 10 or y < 5)
print(not(x == 5))

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

word = "apple"
for letter in word:
    print(letter)

word = "srihas"
for letter in word:
    print(letter)

a = 1
while a < 10:
    print(a)
    a += 1

numbers = [1,2,3,4,5,6,7,8,9]
for number in numbers:
    if number % 2 == 0:
        print("even")
    else:
        print("odd")

num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")

num = int(input("Enter a number: "))
if num > 0:
    if num % 2 == 0:
        print(f"{num} is positive and even")
    else:
        print(f"{num} is positive and odd")
elif num < 0:
    if num % 2 == 0:
        print(f"{num} is Negative and even")
    else:
        print(f"{num} is Negative and odd")
else:
    print(f"{num} is zero")


marks = int(input("Enter marks: "))

if marks > 100 or marks < 0:
    print(f"{marks} are entered wrong")
elif 100 >= marks >= 0:
    if marks >= 90:
        print("Grade: A")
    elif marks >= 75:
        print("Grade: B")
    elif marks >= 60:
        print("Grade: C")
    elif marks >= 50:
        print("Grade: D")
    else:
        print("Grade: F")


total = 0
for i in range(1,6):
    if i % 2 == 0:
        total = total + i
    else:
        total
print("Sum of numbers from 1 to 5:", total)




