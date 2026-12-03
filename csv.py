with open ("csv.csv", "w") as file:
    file.write("Name, Age, City\n")
    file.write("Alice, 30, New York\n")
    file.write("Bob, 25, Los Angeles\n")
    file.write("Charlie, 35, Chicago\n")


with open("csv.csv", "r") as file:
    for line in file:
        print(line.strip())