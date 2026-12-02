def potenza(base, esponente):
    if esponente == 0:
        return 1
    
    else:
        return base*potenza(base, esponente-1)
    
print(potenza(2, 10))