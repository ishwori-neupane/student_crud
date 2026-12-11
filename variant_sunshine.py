def process_data_line(line):
    fields=line.strip().split(",")
    date=fields[1]
    month=int(date[4:6])
    day=int(date[6:8])
    sunshine=float(fields[3])
    return month, day, sunshine

with open("christchurch.csv",encoding="utf-8") as file:
    line = file.readline()
    while line and line.strip():
        line=file.readline()

    file.readlines() #skip the section heading
    file.readline() #skip the column heading

    for line in file:
        if not line.strip():
            break
        month, day, sunshine = process_data_line(line)
        print(month, day, sunshine)