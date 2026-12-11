"""
Esercizio 1 - Diametro di un albero N-ario
Esercitazione in classe - Alberi N-ari

Il **diametro** di un albero è la lunghezza (in numero di archi) del cammino più lungo tra due nodi qualsiasi dell'albero. Questo cammino **non passa necessariamente dalla radice**.

Scrivere la funzione ricorsiva `diametro(nodo)` che riceve la radice di un albero N-ario e restituisce il **diametro**.

Suggerimento: per ogni nodo conviene calcolare **insieme** l'altezza del sottoalbero (in archi) e il diametro del sottoalbero, restituendo una coppia `(altezza, diametro)`. Il cammino più lungo che passa per un nodo usa i due figli con il sottoalbero più profondo. Puoi usare una funzione ausiliaria ricorsiva definita a livello principale.

Esempi per l'albero di esempio:
- il diametro di `n11` (nodi 3, 11, 4) è **2**
- il diametro di `radice` è **3** (es. cammino 2 - 1 - 11 - 3)
- il diametro di un nodo singolo è **0**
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
def diametro(nodo):
    # scrivi qui il tuo codice (puoi usare una funzione ausiliaria ricorsiva)
    pass


if __name__ == "__main__":
    assert diametro(NaryNode(5)) == 0
    assert diametro(n2) == 0
    assert diametro(n11) == 2
    assert diametro(radice) == 3
    print("Esercizio 1: tutti i test sono superati!")
