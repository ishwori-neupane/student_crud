def foo(x=42):
    print(x)
def foo2(x,y=10,*z):
    print(x,y,z)

foo(15)


foo(15,30)

foo2(5,15,25,35)

