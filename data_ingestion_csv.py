import csv

with open("example.csv", "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

with open("example1.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "ID", "city"])
    writer.writerow(["rahul", "1", "warangal"])
    writer.writerow(["sahith", "2", "khammam"])
    writer.writerow(["srihas", "3", "Vijayawada"])

with open("example1.csv", "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

with open("example1.csv", "a", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Swetha", "4", "Hyd"])
    writer.writerow(["Naveen", "5", "Hyd"])

with open("example1.csv", "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)


def read_csv_file(filename):
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


def write_csv_file(filename, data):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(data)


def append_csv_file(filename, data):
    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)

def read_csv_file2(filename):
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row)


read_csv_file("example.csv")

write_csv_file("example1.csv", ["rahul", "6", "Vijayawada"])
read_csv_file("example1.csv")

friends = [["swetha", "7", "hyd"], ["sahith", "8", "hyd"], ["dhanush", "9", "hyd"]]
append_csv_file("example1.csv", friends)
read_csv_file("example1.csv")

read_csv_file2(filename="example.csv")

def write_csv_file2(filename, data):
    with open(filename, "w", newline="") as file:
        filenames = ["ID", "Name", "City"]
        writer = csv.DictWriter(file, fieldnames=filenames)
        writer.writeheader()
        writer.writerows(data)


data = [{"ID": 1, "Name": "Keerthana", "City": "New York"},
        {"ID": 2, "Name": "Rahul", "City": "New York"},
        {"ID": 3, "Name": "Naveen", "City": "New York"},]

write_csv_file2("test1.csv", data)
read_csv_file2(filename="test1.csv")
