lines=['first line','second line','third line']
with open("output.txt","w") as file:
    file.writelines(lines)


lines=['first line\n','second line\n','third line\n']
with open("output.txt","w") as file:
    file.writelines(lines)


