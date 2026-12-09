with open("test2.txt","r") as file:
    for line in file:
        print(line)

with open("test2.txt", "w") as file:
    file.write("Hey this is jagadeesh\n")
    file.write("I am a wonderful guy")
    file.write("Im work in amazon")

