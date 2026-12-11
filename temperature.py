infile=open("mean_temp.txt","r")

mean_temps=[]

for line in infile:
    data=line.split()
    mean_temp=float(data[1])
    mean_temps.append(mean_temp)
print(max(mean_temps))
infile.close()