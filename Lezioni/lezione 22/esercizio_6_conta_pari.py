"""
Esercizio 6 - Contare i valori pari
Esercitazione in classe - Alberi N-ari

Scrivere la funzione ricorsiva `conta_pari(nodo)` che riceve la radice di un albero N-ario e restituisce il **numero di nodi che contengono un valore pari**.

Un valore è pari se `valore % 2 == 0` (attenzione: anche i valori negativi possono essere pari, es. `-4`).

Esempio: per l'albero di esempio i valori pari sono 2, 12 e 4, quindi il risultato è **3**.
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
def _conta_pari(children, res):
    if not children:
        return res
    
    for el in children:
        if el.value %2 == 0:
            res += 1
            
            res = _conta_pari(el.children, res)
            
        else:
            res = _conta_pari(el.children, res)
            
    return res


def conta_pari(nodo):
    if not nodo:
        return 0
    
    res = 0
    
    if nodo.value % 2 == 0:
        res += 1
    aux = _conta_pari(nodo.children, res)
    return aux


if __name__ == "__main__":
    assert conta_pari(NaryNode(4)) == 1
    assert conta_pari(NaryNode(7)) == 0
    assert conta_pari(radice) == 3
    assert conta_pari(n11) == 1
    print("Esercizio 6: tutti i test sono superati!")
