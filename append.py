with open("test3.txt", "r") as file:
    for line in file:
        print(line)

with open("test3.txt", "w") as file:
    file.write("I'm Srihas\n")
    file.write("I work in Microsoft")

with open("test3.txt", "a") as file:
    file.write("\nI live in US")