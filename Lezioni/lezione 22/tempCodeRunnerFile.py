"""
Esercizio 7 - Grado massimo di un albero N-ario
Esercitazione in classe - Alberi N-ari

Il **grado** di un nodo è il suo numero di figli.

Scrivere la funzione ricorsiva `grado_massimo(nodo)` che riceve la radice di un albero N-ario e restituisce il **grado massimo** tra tutti i nodi dell'albero.

- caso base: un nodo senza figli ha grado 0
- caso ricorsivo: il massimo tra il grado del nodo stesso (numero di figli) e i gradi massimi dei sottoalberi dei figli

Esempio: per l'albero di esempio la radice ha 3 figli e il nodo 11 ne ha 4, quindi il risultato è **4**.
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
def _grado_massimo(children, res):
    if not children:
        return res
    
    for el in children:
        res.append(len(el.children))
        
        res = _grado_massimo(el.children, res)
        
    return res

def grado_massimo(nodo):
    if not nodo:
        return 0
    
    
    res = []
    if len(nodo.children) > 0:
        res.append(len(nodo.children))
        
    elif len(nodo.children) == 0:
        res = []
    
    aux = _grado_massimo(nodo.children, res)
    return max(aux)


if __name__ == "__main__":
    assert grado_massimo(NaryNode(5)) == 0
    assert grado_massimo(n2) == 0
    assert grado_massimo(n11) == 4
    assert grado_massimo(radice) == 4
    print("Esercizio 7: tutti i test sono superati!")
