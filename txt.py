def read_txt_file(filename):
    with open(filename, "r") as f:
        content = f.read()
        return content
#print(content)

def write_txt_file(filename, data):
    with open(filename, "w") as f:
        f.write(data)
        return data
#print(data)


def append_txt_file(filename, data):
    with open(filename, "a") as f:
        f.write(data)
        return data
#print(data)


data = read_txt_file("test1.txt")
print(data)

data1 = write_txt_file("test4.txt", "Hi guys")
print(data1)

data2 = append_txt_file("test4.txt", "\nThis is Rahul")
print(data2)
