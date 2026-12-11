"""
Esercizio 4 - Percorso dalla radice fino ad un valore
Esercitazione in classe - Alberi N-ari

Scrivere la funzione ricorsiva `trova_percorso(nodo, valore)` che riceve la radice di un albero N-ario e un valore intero, e restituisce la **lista dei valori lungo il cammino dalla radice fino al primo nodo che contiene `valore`** (radice e nodo trovato compresi).

- se il valore non è presente nell'albero, il risultato è `None`
- se il valore è quello della radice, il percorso è `[valore]`

Suggerimento: cerca il valore in ciascun sottoalbero dei figli; appena ne trovi uno che non è `None`, aggiungi in testa il valore del nodo corrente.

Esempi per l'albero di esempio:
- `trova_percorso(radice, 19)` -> `[1, 11, 19]`
- `trova_percorso(radice, 1)` -> `[1]`
- `trova_percorso(radice, 99)` -> `None`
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
def trova_percorso(nodo, valore):
    # scrivi qui il tuo codice
    pass


if __name__ == "__main__":
    assert trova_percorso(radice, 19) == [1, 11, 19]
    assert trova_percorso(radice, 1) == [1]
    assert trova_percorso(radice, 2) == [1, 2]
    assert trova_percorso(radice, 99) is None
    print("Esercizio 4: tutti i test sono superati!")
