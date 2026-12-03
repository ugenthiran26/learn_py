with open("csv_file.csv", "r") as file:
    lines = file.readlines()
    for line in lines[1:]:  # Skip the header line
        columns = line.strip().split(",")
        age = columns[1]  # Assuming 'Age' is the second column
        print(f"Age: {age}")