def sumarray(l):
    if len(l) == 0:
        return 0
    
    return l[0]+sumarray(l[1:])

print(sumarray([1, 2, 3, 4, 5]))

def stampa(n):
    pass