def max(a,b,c):
    if a>b:
        if a>c:
            return a
        else:
            return c
    elif b>c:
        return b
    else:
        return c
print(max(4,3,1))