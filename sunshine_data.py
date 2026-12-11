with open("christchurch.csv",encoding="utf-8") as file:
    line = file.readline()
    while line and line.strip():
        line=file.readline()

    file.readlines() #skip the section heading
    file.readline() #skip the column heading

    for line in file:
        if not line.strip():
            break
        fields=line.strip().split("")
        date=fields[1]

        print(int(date[4:6]),int(date[6:8]),float(fields[2]))
   