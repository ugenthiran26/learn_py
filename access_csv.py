import csv

with open("csv_file.csv", "r") as file:
    csv_reader = csv.DictReader(file, skipinitialspace=True)
    for row in csv_reader:
        print(f"Age: {row['Age']}")
        
