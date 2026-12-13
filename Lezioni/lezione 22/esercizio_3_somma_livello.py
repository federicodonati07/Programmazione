"""
Esercizio 3 - Somma dei valori di un livello
Esercitazione in classe - Alberi N-ari

Il **livello** di un nodo è la sua profondità: la radice è al livello 0, i suoi figli al livello 1, e così via.

Scrivere la funzione ricorsiva `somma_livello(nodo, k)` che riceve la radice di un albero N-ario e un intero `k >= 0` e restituisce la **somma dei valori dei nodi che si trovano al livello k**. Se nell'albero non ci sono nodi a quel livello, il risultato è **0**.

Suggerimento: ad ogni chiamata ricorsiva al figlio il livello da cercare diminuisce di 1.

Esempi per l'albero di esempio:
- livello 0 -> 1
- livello 1 -> 2 + 11 + 12 = 25
- livello 2 -> 3 + 4 + (-7) + 19 = 19
- livello 3 -> 0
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
def _somma_livello(children, k, res, lvl):
    if not children:
        return res
    
    for el in children:
        if lvl == k:
            res += el.value
        
        else:
            res = _somma_livello(el.children, k, res, lvl+1)
            
    return res
            
    


def somma_livello(nodo, k):
    if not nodo:
        return 0
    
    if k == 0:
        return nodo.value
    
    res = 0
    lvl = 0
    aux = _somma_livello(nodo.children, k, res, lvl+1)
    return aux


if __name__ == "__main__":
    assert somma_livello(radice, 0) == 1
    assert somma_livello(radice, 1) == 25
    assert somma_livello(radice, 2) == 19
    assert somma_livello(radice, 3) == 0
    assert somma_livello(NaryNode(7), 0) == 7
    print("Esercizio 3: tutti i test sono superati!")
