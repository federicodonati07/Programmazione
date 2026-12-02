#!/usr/bin/env python3
# -*- coding: utf-8 -*-

################################################################################
""" Operazioni da fare PRIMA DI TUTTO:
 1) Salvare il file come program.py
 2) Assegnare le variabili sottostanti con il tuo
    NOME, COGNOME, NUMERO DI MATRICOLA

Per superare la simulazione e' necessario ottenere il punteggio 18 o più.
(15 per studenti con DSA)
"""
nome       = "Federico"
cognome    = "Donati"
matricola  = "2306212"
################################################################################


#%% ---------------------------- EX 3 ---------------------------- #

'''
Ex 3: 6 punti
Implementa la funzione ex3(dirin, K, extensions) che, dato il percorso di una directory dirin,
un intero K e una lista di estensioni target (es. ['txt', 'pdf']), deve trovare tutte
le directory che contengono un numero sufficiente di file con una delle estensioni specificate.

Restituisci un dizionario che ha:
  - Come chiavi: il path completo (stringa) di ogni directory (usando '/' come separatore).
    La chiave della directory dirin è dirin stesso (senza '/' finale); la chiave di una
    sottodirectory è la chiave della directory che la contiene, seguita da '/' e dal nome.
  - Come valori: il numero totale di file (conteggiati ricorsivamente in tutti i sottolivelli)
    la cui estensione è presente nella lista extensions.
Il dizionario deve includere solo le directory in cui il conteggio totale di tali file
è strettamente maggiore di K.

Precisazioni:
  - l'estensione di un file è ciò che segue l'ultimo punto del nome:
    'backup.tar.txt' ha estensione 'txt', 'archivio.txt.bak' ha estensione 'bak'.
    I nomi senza punto non hanno estensione.
  - il confronto con extensions è sensibile alle maiuscole: 'NOTE.TXT' non è 'txt'.

La funzione deve essere ricorsiva, oppure chiamare una funzione ricorsiva top-level,
ossia definita esternamente ed al suo stesso livello nel file corrente.

Esempio:
Se la directory 'ex3/t3' contiene i file 'l1/nota.txt', 'l1/l2/l3/f.txt' e 'l1/l2/l3/g.pdf'
l'esecuzione di ex3('ex3/t3', 0, ['txt']) restituisce
{'ex3/t3': 2, 'ex3/t3/l1': 2, 'ex3/t3/l1/l2': 1, 'ex3/t3/l1/l2/l3': 1}
'''
import os


def _visita(curr_dir, K, ext_set, res):
    tot_file = 0

    for name in os.listdir(curr_dir):
        full_path = f"{curr_dir}/{name}"

        if os.path.isdir(full_path):
            tot_file += _visita(full_path, K, ext_set, res)
        elif os.path.isfile(full_path) and "." in name:
            ext = name.rsplit(".", 1)[1]
            if ext in ext_set:
                tot_file += 1

    if tot_file > K:
        res[curr_dir] = tot_file

    return tot_file


def ex3(dirin, K, extensions):
    ext_set = set(extensions)
    res = {}
    _visita(dirin.rstrip("/"), K, ext_set, res)
    return res
    
    


# print(ex3('ex3/t3', 0, ['txt']))
