def our_max(first,*rest):
    biggest=first
    for value in rest:
        if value>biggest:
            biggest=value
    return biggest

our_max(5,8,4,9,70,7,3,7)
print(our_max(5,8,4,9,70,7,3,7))