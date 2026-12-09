secret_number = 7
guess = 0
i = 0
for i in range(0,3):
        guess = int(input("Guess a number(1-10): "))
        if guess < secret_number:
            print("Too low")
        elif guess > secret_number:
            print("Too high")
        else:
            print("Congratulations! you guessed it")
            break
else:
    print("you're out of attempts")


a = int(input("Enter First number: "))
b = int(input("Enter Second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("a is greater than b" if a > b else "a is less than b")
print("b is greater than a" if b > a else "b is less than a")
print("a is equal to b" if a == b else "a is not equal to b")