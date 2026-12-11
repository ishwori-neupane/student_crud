# print the first five lines using lines[:5] and a for loop. 
# use line.rstrip() before printing each line
with open("demo.txt", "r", encoding="utf-8") as input_file:
    lines=input_file.readlines()
for line in lines[:5]:
    print(line.rstrip())   


    #count lines containig "fairy", ignoring case, Test with fairy in line.lower()
fairy_count=0
for line in lines:
    if "fairy" in line.lower():
        fairy_count+=1
print(f"Number of lines containing 'fairy': {fairy_count}")



#write the count to summary.txt using open("summary.txt","w",enchoding="utf-8") and write().
with open("summary.txt","w",encoding="utf-8") as output_file:
    output_file.write(f"Number of lines containing 'fairy': {fairy_count}\n")





