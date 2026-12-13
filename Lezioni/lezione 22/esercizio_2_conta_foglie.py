"""
Esercizio 2 - Contare le foglie di un albero N-ario
Esercitazione in classe - Alberi N-ari

Una **foglia** è un nodo che non ha figli.

Scrivere la funzione ricorsiva `conta_foglie(nodo)` che riceve la radice di un albero N-ario e restituisce il **numero di foglie** dell'albero.

- caso base: un nodo senza figli è una foglia e conta 1
- caso ricorsivo: somma delle foglie dei sottoalberi dei figli (un nodo con figli non conta)

Esempio: per l'albero di esempio il risultato è **6** (foglie: 2, 3, 4, -7, 19, 12).
"""


class NaryNode:
    def __init__(self, value, children=None):
        self.value = value
        # careful with mutable defaults: create a new list each time
        self.children = [] if children is None else children

# albero di esempio
n2  = NaryNode(2)
n3  = NaryNode(3)
n4  = NaryNode(4)
n13 = NaryNode(-7)
n19 = NaryNode(19)
n11 = NaryNode(11, [n3, n4, n13, n19])
n12 = NaryNode(12)
radice = NaryNode(1, [n2, n11, n12])


# Scrivi qui la funzione richiesta
def _conta_foglie(children, res):
    if not children:
        return res
    
    for el in children:
        if len(el.children) == 0:
            res += 1
            
        else:
            res = _conta_foglie(el.children, res)
    
    return res
    
    
    

def conta_foglie(nodo):
    if not nodo:
        return 
    if not nodo.children:
        return 1
    
    res = 0
    aux = _conta_foglie(nodo.children, res)
    return aux


if __name__ == "__main__":
    assert conta_foglie(NaryNode(5)) == 1
    assert conta_foglie(radice) == 6
    assert conta_foglie(n11) == 4
    assert conta_foglie(n12) == 1
    print("Esercizio 2: tutti i test sono superati!")
