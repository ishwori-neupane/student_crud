x=10
def blah():
    # print(x)
    global x
    x=20
print("initially x is ",x)


blah()

print("post blah x is ", x)