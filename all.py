with open("test1.txt", "r") as file:
    data = file.read()
print(data)

with open("test2.txt", "w") as file:
    file.write("Hey this is jagadish\n")
    file.write("I am good boy\n")
    file.write("Ramudu manchi baludu")

with open("test2.txt", "r") as file:
    print(file.read())


with open("test3.txt", "a") as file:
    file.write("\nHey this is Rahul Jagadish Kothapeta\n")
    file.write("I am a very good boy")

with open("test3.txt", "r") as file:
    print(file.read())