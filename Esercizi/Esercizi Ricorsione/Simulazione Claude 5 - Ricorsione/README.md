# Simulazione Claude 5: ricorsione

Simulazione per l'esonero del 9 dicembre, nello stesso formato del corso
(`program.py` + `grade.py` + `testlib.py`, come `esame_ex3`).
5 esercizi, 30 punti, si passa con 18. **Tempo consigliato: 2 ore.**

**Tutti gli esercizi devono essere ricorsivi.** `grade.py` lo controlla come il
correttore ufficiale: `exN` deve chiamare se stessa, oppure chiamare direttamente una
funzione di appoggio **definita al primo livello del file** che chiama se stessa.
Una funzione di appoggio definita *dentro* `exN` non conta, e una soluzione con soli
cicli vale 0 anche se il risultato è giusto.

| Esercizio | Punti | Argomento | Schema (vedi walkthrough) | Tempo indicativo |
|---|---|---|---|---|
| ex1 | 5 | decomprimere una stringa tipo `'3a2bc'` | primo pezzo + resto | 15 min |
| ex2 | 6 | somma pesata per profondità in una lista annidata | for + ricorsione sulle sottoliste, parametro in più | 20 min |
| ex3 | 6 | somme dei percorsi radice-foglia in un albero binario | albero binario (None è il caso base) | 20 min |
| ex4 | 6 | file più profondi in un albero di directory | os.listdir + ricorsione sulle sottodirectory | 25 min |
| ex5 | 7 | tutti i modi di formare un importo con delle monete | combinazioni: "uso la prima moneta / non la uso" | 35 min |

Prima di scrivere codice, per ogni esercizio scrivi su carta le **4 proprietà** del prof:
caso base, riduzione, convergenza, composizione. Poi provalo a mano su un esempio piccolo.

## Come si usa

1. Apri `program.py`, scrivi nome, cognome e matricola.
2. Sostituisci i `pass` con il tuo codice (è l'unico file da modificare).
3. Dalla cartella della simulazione lancia:

```
python grade.py              # tutti i test
python grade.py ex3          # solo i test di ex3 (puoi metterne più di uno)
python grade.py --debug      # con lo stack trace completo degli errori
```

## Come leggere l'output di grade.py

- **verde** ✔: test superato, con i punti presi.
- **rosso** ✘: test sbagliato. Sotto trovi cosa era atteso e cosa hai restituito,
  oppure la riga di `program.py` dove è avvenuto l'errore.
- **giallo** ⚠: avvisi e suggerimenti (funzione non implementata, funzione NON ricorsiva,
  funzione di appoggio definita nel posto sbagliato, modi ripetuti in ex5, ...).
- `RecursionError`: la ricorsione non finisce. Controlla il caso base e la convergenza.

I colori si spengono con `NO_COLOR=1 python grade.py`
(su Windows PowerShell: `$env:NO_COLOR=1; python grade.py`).

Non modificare le cartelle `ex4/t1 ... ex4/t4` (alcune directory sono vuote apposta,
e `ex4/t3/.nascosta` è nascosta apposta).
