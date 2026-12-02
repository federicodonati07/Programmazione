'''
Esercizio: Somma delle cifre pari

Scrivi una funzione ricorsiva in Python chiamata somma_cifre_pari(n) che prenda in input un numero intero positivo n e restituisca la somma delle sole cifre pari che lo compongono.

Vincoli:
- Non puoi convertire il numero in stringa (str(n) è vietato).
- Non puoi usare cicli for o while.

Esempi di output atteso:
- somma_cifre_pari(4821) -> 14 (perché 4 + 8 + 2 = 14, mentre 1 è dispari e si ignora)
- somma_cifre_pari(1357) -> 0 (nessuna cifra pari)
- somma_cifre_pari(204) -> 6 (perché 2 + 0 + 4 = 6)
'''

def somma_cifre_pari(N):
    n = N
    if n == 0:
        return 0
    
    else:
        ultima_cifra = n%10
        
        if ultima_cifra % 2 == 0:
            return ultima_cifra+somma_cifre_pari(n//10)
        
        else:
            return somma_cifre_pari(n//10)
    
    

print(somma_cifre_pari(4821)) # valore atteso 14