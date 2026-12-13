"""
Esercizio 5 - Valore massimo di un albero N-ario
Esercitazione in classe - Alberi N-ari

Scrivere la funzione ricorsiva `massimo_valore(nodo)` che riceve la radice di un albero N-ario e restituisce il **valore più grande** presente nell'albero.

- caso base: un nodo senza figli restituisce il proprio valore
- caso ricorsivo: il massimo tra il valore del nodo e i massimi dei sottoalberi dei figli

Esempio: per l'albero di esempio il risultato è **19**.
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
def _massimo_valore(children, res):
    if not children:
        return res
    
    for el in children:
        res.append(el.value)
        
        res = _massimo_valore(el.children, res)
        
    return res


def massimo_valore(nodo):
    if not nodo:
        return 0
    
    res = [nodo.value]
    aux = _massimo_valore(nodo.children, res)
    return max(aux)


if __name__ == "__main__":
    assert massimo_valore(NaryNode(5)) == 5
    assert massimo_valore(radice) == 19
    assert massimo_valore(n11) == 19
    assert massimo_valore(n2) == 2
    print("Esercizio 5: tutti i test sono superati!")
