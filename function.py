
def class_name(name):
    print("Hello welcome to the," + name + "!")

def greet_name(name):
    print("Hello " + name + "!")

class_name("SQL")

greet_name("srihas")

def hello():
    print("Hello World!")

hello()

def power(base, exponent=2):
    return base ** exponent

print(power(3))
print(power(3, 2))

def add_numbers(*args):
    print(sum(args))

add_numbers(1, 2, 3)

def print_values(*args):
    for value in args:
        print(value)
print_values("apple","banana","orange")
'''
add_numbers(range(5))
'''
file = open("Transcript-1.txt", "r")
content = file.read()
file.close()