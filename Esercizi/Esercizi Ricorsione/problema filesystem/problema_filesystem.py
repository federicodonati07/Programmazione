import os

# scrivere una funzione che, dato il percorso ad una cartella P, crea una lista contenente il percorso completo di tutti i file e tutte le cartelle contenuti in P e in tutte le sue sottocartelle, ricorsivamente (cioè a qualsiasi livello di profondità)
# la funzione implementa l'equivalente della funzione predefinita os.walk(), però lo fa senza usare os.walk(), che quindi non può essere usata per risolvere il problema

def leggi_sottocartelle(percorso_cartella):
    lista_oggetti = os.listdir(percorso_cartella)
    lista_cartelle = []
    for O in lista_oggetti:
        if os.path.isdir(percorso_cartella + "/" + O):
            lista_cartelle.append(O)
    return lista_cartelle

def leggi_file(percorso_cartella):
    lista_oggetti = os.listdir(percorso_cartella)
    lista_file = []
    for O in lista_oggetti:
        if not os.path.isdir(percorso_cartella + "/" + O):
            lista_file.append(O)
    return lista_file

percorso = "ex2"
L = leggi_file(percorso)

print("la cartella", percorso, "contiene:")
for O in L:
    print(O)
    
    
    
    
    
    
    
    
    
    
    
    
    