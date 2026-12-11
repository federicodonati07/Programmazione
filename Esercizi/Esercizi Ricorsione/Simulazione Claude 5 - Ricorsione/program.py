#!/usr/bin/env python3
# -*- coding: utf-8 -*-

################################################################################
""" Operazioni da fare PRIMA DI TUTTO:
 1) Assegnare le variabili sottostanti con il tuo
    NOME, COGNOME, NUMERO DI MATRICOLA
 2) Sostituire i 'pass' con il tuo codice. Puoi aggiungere tutte le funzioni
    di appoggio che vuoi, ma definiscile FUORI dalle exN (al primo livello del file).

SIMULAZIONE CLAUDE 5 - RICORSIONE
TUTTI gli esercizi devono essere risolti in modo RICORSIVO: la funzione exN deve
chiamare se stessa, oppure chiamare direttamente una funzione ricorsiva definita
al primo livello di questo file (top-level). Se non è ricorsiva, l'esercizio vale 0
anche se il risultato è giusto (come all'esame).

Per superare la simulazione è necessario ottenere 18 punti o più su 30.
"""
nome       = "NOME"
cognome    = "COGNOME"
matricola  = "MATRICOLA"
################################################################################

import os
import tree


#%% ---------------------------- EX 1 ---------------------------- #
'''
Ex 1: 5 punti
Un codice compresso è una stringa formata da "pezzi" uno dopo l'altro.
Ogni pezzo è un numero intero N (scritto con UNA O PIÙ cifre) seguito da un
carattere che NON è una cifra, e significa "questo carattere ripetuto N volte".
Il numero può mancare: in quel caso vale 1. N può anche essere 0.

Implementa la funzione ricorsiva ex1(codice) che restituisce la stringa decompressa.

Esempi:
    ex1('3a2bc')    -> 'aaabbc'
    ex1('ciao')     -> 'ciao'
    ex1('12x')      -> 'xxxxxxxxxxxx'
    ex1('')         -> ''
'''
def ex1(codice : str) -> str:
    pass


#%% ---------------------------- EX 2 ---------------------------- #
'''
Ex 2: 6 punti
Una lista annidata contiene numeri interi e altre liste annidate (anche vuote),
a qualsiasi profondità. Ogni numero ha un "peso" uguale alla sua profondità:
i numeri che stanno direttamente nella lista L pesano 1, quelli dentro una
sottolista di L pesano 2, quelli in una sotto-sottolista pesano 3, e così via.

Implementa la funzione ricorsiva ex2(L) che restituisce la somma di ogni numero
moltiplicato per il suo peso. La lista L NON deve essere modificata.

Esempio:
    ex2([1, [2, 3], 4])  ->  1*1 + 2*2 + 3*2 + 4*1 = 15
    ex2([])              ->  0
'''
def ex2(L : list) -> int:
    pass


#%% ---------------------------- EX 3 ---------------------------- #
'''
Ex 3: 6 punti
Gli alberi binari sono definiti dalla classe tree.BinaryTree (file tree.py):
ogni nodo ha gli attributi value (un intero), left e right (un altro nodo oppure None).
Una FOGLIA è un nodo che non ha né figlio sinistro né figlio destro.

Implementa la funzione ricorsiva ex3(root) che, data la radice di un albero
(oppure None, se l'albero è vuoto), restituisce la lista delle somme dei valori
lungo ogni percorso che va dalla radice a una foglia. Le somme devono essere
nell'ordine delle foglie da sinistra a destra.

Esempio:
            1
          /   \
         2     3            percorsi: 1-2, 1-3-4, 1-3-5
              / \
             4   5          ex3(radice) -> [3, 8, 9]

ATTENZIONE: i metodi fromList/toList/__eq__/randomTree di tree.py servono solo ai test.
'''
def ex3(root : tree.BinaryTree | None) -> list[int]:
    pass


#%% ---------------------------- EX 4 ---------------------------- #
'''
Ex 4: 6 punti
Implementa la funzione ricorsiva ex4(dirin) che, dato il percorso di una directory
dirin (senza '/' finale), esplora dirin e tutte le sue sottodirectory e restituisce
una tupla (profondità, lista) dove:
  - profondità è la profondità MASSIMA a cui si trova un FILE: i file che stanno
    direttamente in dirin hanno profondità 0, quelli in una sua sottodirectory 1, ecc.
  - lista è la lista, in ordine alfabetico, dei percorsi completi dei file che si
    trovano a quella profondità. Il percorso è dirin seguito da '/' e dai nomi
    delle directory e del file, separati da '/'.
Le directory non contano come file (anche se sono vuote).
Ignora completamente i file e le directory il cui nome inizia con '.'
Se non c'è nessun file, restituisci (-1, []).
Usa os.listdir e os.path.isdir (NON os.walk, NON glob).

Esempio: se la directory 'ex4/t1' contiene
    a.txt   b/c.txt   b/d/e.txt   b/d/f.pdf   g/h.txt
ex4('ex4/t1') -> (2, ['ex4/t1/b/d/e.txt', 'ex4/t1/b/d/f.pdf'])
'''
def ex4(dirin : str) -> tuple[int, list[str]]:
    pass


#%% ---------------------------- EX 5 ---------------------------- #
'''
Ex 5: 7 punti
Hai a disposizione dei tipi di monete (una lista di interi positivi tutti diversi,
NON necessariamente ordinata) e di ogni tipo puoi usare quante monete vuoi.

Implementa la funzione ricorsiva ex5(monete, importo) che restituisce TUTTI i modi
diversi di formare esattamente l'importo. Ogni modo è una tupla con i valori delle
monete usate in ordine NON crescente (dalla più grande alla più piccola).
Due modi che usano le stesse monete in ordine diverso sono lo STESSO modo: va
restituito una volta sola. La lista finale va ordinata con sorted().
Se l'importo è 0 c'è un solo modo: la tupla vuota. La lista monete NON deve
essere modificata.

Esempio:
    ex5([1, 2, 5], 5) -> [(1, 1, 1, 1, 1), (2, 1, 1, 1), (2, 2, 1), (5,)]
    ex5([4, 6], 7)    -> []
'''
def ex5(monete : list[int], importo : int) -> list[tuple[int, ...]]:
    pass


################################################################################
if __name__ == '__main__':
    # Scrivi qui i tuoi test personali, ad esempio:
    # print(ex1('3a2bc'))
    pass
