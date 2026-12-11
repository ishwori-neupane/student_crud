
lines = []

# Step 1: Read the original file
with open("christchurch.txt", "r", encoding="utf-8") as input_file:
    lines = input_file.readlines()

# Step 2: Define where actual data starts
first_row = 1

# Step 3: Create the output CSV file
with open("christchurch.csv", "w", encoding="utf-8") as output:
    output.write("month,day,sunshine_hours\n")

    for line in lines[first_row:]:

        if line.strip() == "":
            break

        fields = line.strip().split(",")

        if len(fields) < 4:
            continue

        date = fields[1]
        month = int(date[4:6])
        day = int(date[6:8])
        sunshine = float(fields[3])

        output.write(f"{month},{day},{sunshine}\n")
