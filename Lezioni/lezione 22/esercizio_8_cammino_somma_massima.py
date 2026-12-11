"""
Esercizio 8 - Cammino dalla radice a una foglia con somma massima
Esercitazione in classe - Alberi N-ari

Un **cammino dalla radice a una foglia** è la sequenza di nodi che parte dalla radice e arriva ad un nodo senza figli, scendendo ad ogni passo in un figlio.

Scrivere la funzione ricorsiva `somma_cammino_massimo(nodo)` che riceve la radice di un albero N-ario e restituisce la **massima somma dei valori lungo un cammino dalla radice ad una foglia**.

- caso base: una foglia restituisce il proprio valore
- caso ricorsivo: il valore del nodo più il massimo tra le somme dei cammini nei sottoalberi dei figli

Esempi per l'albero di esempio:
- `somma_cammino_massimo(radice)` -> **31** (cammino 1 - 11 - 19)
- `somma_cammino_massimo(n11)` -> **30** (cammino 11 - 19)
- `somma_cammino_massimo(NaryNode(5))` -> **5**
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
def somma_cammino_massimo(nodo):
    # scrivi qui il tuo codice
    pass


if __name__ == "__main__":
    assert somma_cammino_massimo(NaryNode(5)) == 5
    assert somma_cammino_massimo(n11) == 30
    assert somma_cammino_massimo(radice) == 31
    assert somma_cammino_massimo(n12) == 12
    print("Esercizio 8: tutti i test sono superati!")
