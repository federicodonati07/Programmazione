# Esercizi progressivi sulla ricorsione (per l'esonero del 9 dicembre)
# Stesso formato di "Esercizi Ricorsione/esercizi 06/esercizi.py" del corso:
# sostituisci i 'pass', lancia il file e guarda i test (verde = superato).
#
# REGOLA: TUTTE le funzioni devono essere ricorsive (come all'esame). Il controllo
# qui sotto ti avvisa in giallo se una funzione non lo è. Le funzioni di appoggio
# (es. con un indice o un accumulatore in più) definiscile FUORI, al primo livello.
#
# Prima di ogni esercizio scrivi in un commento le 4 proprietà:
#   caso base / riduzione / convergenza / composizione
#
# Ignorare le righe fino a "INIZIO ESERCIZI" (servono per eseguire i test)
from typing import Any, Callable, List
import ast, inspect, sys
import tree


class bcolors:
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'


def _e_ricorsiva(func):
    """Vero se func chiama se stessa o chiama una funzione top-level di questo file che chiama se stessa."""
    try:
        modulo = ast.parse(inspect.getsource(sys.modules[__name__]))
    except (OSError, TypeError):
        return True
    funcs = {n.name: n for n in modulo.body if isinstance(n, ast.FunctionDef)}
    chiamate = lambda nodo: {c.func.id for c in ast.walk(nodo)
                             if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}
    nome = func.__name__
    if nome not in funcs:
        return False
    if nome in chiamate(funcs[nome]):
        return True
    return any(c in funcs and c != nome and c in chiamate(funcs[c]) for c in chiamate(funcs[nome]))


_avvisati = set()

# Esegue un test e controlla il risultato
def check_test(func: Callable, expected: Any, *args: List[Any]):
    func_str = func.__name__
    args_str = ', '.join(f'albero {arg.toList()}' if isinstance(arg, tree.BinaryTree) else repr(arg)
                         for arg in args)
    try:
        result = func(*args)
        if result is None and expected is not None:
            print(f'{bcolors.WARNING}{func_str}: non implementata (restituisce None){bcolors.ENDC}')
            return
        result_str = repr(result)
        expected_str = repr(expected)
        test_outcome = "superato" if (result == expected) else "fallito"
        color = bcolors.OKGREEN if (result == expected) else bcolors.FAIL
        print(f'{color}Test di {func_str} con input {args_str} {test_outcome}. Risultato: {result_str} Atteso: {expected_str}{bcolors.ENDC}')
        if func.__module__ == __name__ and func_str not in _avvisati and not _e_ricorsiva(func):
            _avvisati.add(func_str)
            print(f'{bcolors.WARNING}  ATTENZIONE: {func_str} NON è ricorsiva: all\'esame varrebbe 0!{bcolors.ENDC}')
    except RecursionError:
        print(f'{bcolors.FAIL}ERRORE: {func_str}({args_str}) => RecursionError: manca il caso base '
              f'o la chiamata non si avvicina al caso base{bcolors.ENDC}')
    except BaseException as error:
        print(f'{bcolors.FAIL}ERRORE: {func_str}({args_str}) => {error!r}{bcolors.ENDC}')


# ============================== INIZIO ESERCIZI ==============================

# ---------------------------------------------------------------------------
# LIVELLO 1: riscaldamento (numeri e stringhe, schema "primo + resto")
# ---------------------------------------------------------------------------

# 1. Restituire il numero di cifre di un intero n >= 0. Senza str() e senza cicli.
#    conta_cifre(4821) -> 4,  conta_cifre(7) -> 1,  conta_cifre(0) -> 1
#    Domanda guida: qual è il numero più piccolo per cui conosci subito la risposta?
def conta_cifre(n: int) -> int:
    if n < 10:
        return 1
    
    else:
        return 1 + conta_cifre(n // 10)
        
        
        


# 2. Restituire il prodotto dei soli elementi DISPARI della lista (1 se non ce ne sono).
#    prodotto_dispari([3, 4, 5]) -> 15,  prodotto_dispari([2, 4]) -> 1
def prodotto_dispari(L: list) -> int:
    if len(L) == 0:
        return 1
    
    else:
        if L[0]%2 != 0:
            return L[0]*prodotto_dispari(L[1:])
        
        if L[0]%2==0:
            return prodotto_dispari(L[1:])
            
    
    

# 3. Contare quante volte il carattere c compare nella stringa s. Senza .count().
#    conta_carattere('banana', 'a') -> 3
def conta_carattere(s: str, c: str) -> int:
    if len(s) == 0:
        return 0
    
    else:
        if s[0] == c:
            return 1 + conta_carattere(s[1:], c)
        
        else:
            return conta_carattere(s[1:], c)
    


# 4. Restituire la rappresentazione binaria (stringa) di n >= 0. Senza bin().
#    in_binario(5) -> '101',  in_binario(0) -> '0',  in_binario(8) -> '1000'
#    Domanda guida: l'ULTIMA cifra binaria di n è n % 2. E le altre cifre di chi sono il binario?
def in_binario(n: int) -> str:
    if n == 0:
        return "0"
    elif n == 1:
        return "1"
    
    else:
        return in_binario(n//2)+str(n%2)


# 5. Raddoppiare ogni carattere della stringa.
#    raddoppia('abc') -> 'aabbcc',  raddoppia('') -> ''
def raddoppia(s: str) -> str:
    if len(s) == 0:
        return ""
    
    else:
        return (s[0] * 2) + raddoppia(s[1:])


# ---------------------------------------------------------------------------
# LIVELLO 2: indici, accumulatori, liste annidate
# ---------------------------------------------------------------------------

# 6. Ricerca binaria: L è ordinata in modo crescente. Restituire True se x è in L.
#    Usa una funzione di appoggio top-level _ricerca(L, x, inizio, fine) che lavora
#    con gli INDICI (senza creare sottoliste con lo slicing), come _palindromaP2 nelle slide.
#    ricerca_binaria([1, 3, 5, 7, 9], 7) -> True,  ricerca_binaria([1, 3, 5], 4) -> False
def ricerca_binaria(L: list, x: int) -> bool:
    pass


# 7. Somma di tutti i numeri in una lista annidata (le sottoliste possono essere vuote).
#    somma_annidata([1, [2, [3, 4]], [], 5]) -> 15
#    Domanda guida: per ogni elemento, è un numero o una lista? Cosa fai nei due casi?
def somma_annidata(L: list) -> int:
    pass


# 8. Profondità di una lista annidata: una lista senza sottoliste ha profondità 1,
#    ogni livello di annidamento aggiunge 1.
#    profondita([1, 2]) -> 1,  profondita([1, [2, [3]]]) -> 3,  profondita([]) -> 1,  profondita([[[]]]) -> 3
def profondita(L: list) -> int:
    pass


# 9. Eliminare i caratteri UGUALI CONSECUTIVI, lasciandone uno solo.
#    togli_doppie('aabbbcaa') -> 'abca',  togli_doppie('') -> ''
def togli_doppie(s: str) -> str:
    pass


# 10. Restituire True se la lista è ordinata in modo NON decrescente.
#     e_ordinata([1, 2, 2, 5]) -> True,  e_ordinata([3, 1]) -> False,  e_ordinata([]) -> True
def e_ordinata(L: list) -> bool:
    pass


# 11. Altezza di un albero binario (tree.BinaryTree): l'albero vuoto (None) ha altezza 0,
#     un nodo da solo ha altezza 1.
def altezza(root) -> int:
    pass


# 12. Numero di FOGLIE di un albero binario (nodi senza figli). None -> 0.
def conta_foglie(root) -> int:
    pass


# ---------------------------------------------------------------------------
# LIVELLO 3: livello esonero (combinazioni e "scelte")
# ---------------------------------------------------------------------------

# 13. Contare quanti sottoinsiemi della lista L (presi per POSIZIONE: due 1 in posizioni
#     diverse sono elementi diversi) hanno somma esattamente k. Il sottoinsieme vuoto ha somma 0.
#     conta_somma([1, 2, 3], 3) -> 2   ({3} e {1, 2}),   conta_somma([], 0) -> 1
#     Domanda guida: è lo stesso "albero delle scelte" del power set visto a lezione:
#     il primo elemento lo prendo o non lo prendo? Cosa resta da fare nei due casi?
def conta_somma(L: list, k: int) -> int:
    pass


# 14. Tutte le permutazioni di una stringa con caratteri distinti, in una lista ordinata.
#     permutazioni('abc') -> ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
#     Domanda guida: quale carattere metto per primo? (prova tutte le scelte)
def permutazioni(s: str) -> list:
    pass


# 15. Tutte le sottoliste di k elementi di L (mantenendo l'ordine di L), in una lista ordinata.
#     combinazioni([1, 2, 3, 4], 2) -> [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
#     combinazioni([1, 2], 0) -> [[]],   combinazioni([1, 2], 3) -> []
#     Domanda guida: il primo elemento lo prendo o non lo prendo?
def combinazioni(L: list, k: int) -> list:
    pass


# 16. Tutte le stringhe di n coppie di parentesi tonde BILANCIATE, in una lista ordinata.
#     parentesi(2) -> ['(())', '()()'],   parentesi(0) -> ['']
#     Suggerimento: funzione di appoggio _parentesi(aperte_rimaste, chiuse_rimaste, prefisso)
def parentesi(n: int) -> list:
    pass


# 17. Una griglia è una lista di stringhe uguali di lunghezza, '.' = libero, '#' = muro.
#     Contare i percorsi dalla casella in alto a sinistra a quella in basso a destra
#     muovendosi solo a DESTRA o in BASSO, senza passare sui muri.
#     conta_percorsi(['...', '...']) -> 3,   conta_percorsi(['.#', '..']) -> 1
def conta_percorsi(griglia: list) -> int:
    pass


# ================================ TEST ======================================
T = tree.BinaryTree.fromList
A1 = T([1, [2, None, None], [3, [4, None, None], [5, None, None]]])
A2 = T([5, [3, None, [-2, None, [9, None, None]]], None])

check_test(conta_cifre, 4, 4821)
check_test(conta_cifre, 1, 7)
check_test(conta_cifre, 1, 0)
check_test(conta_cifre, 6, 100000)
check_test(prodotto_dispari, 15, [3, 4, 5])
check_test(prodotto_dispari, 1, [2, 4])
check_test(prodotto_dispari, 1, [])
check_test(prodotto_dispari, -21, [-7, 3, 10])
check_test(conta_carattere, 3, 'banana', 'a')
check_test(conta_carattere, 0, 'banana', 'z')
check_test(conta_carattere, 0, '', 'a')
check_test(in_binario, '101', 5)
check_test(in_binario, '0', 0)
check_test(in_binario, '1', 1)
check_test(in_binario, '1000', 8)
check_test(in_binario, '11111111', 255)
check_test(raddoppia, 'aabbcc', 'abc')
check_test(raddoppia, '', '')
check_test(raddoppia, '  !!', ' !')

check_test(ricerca_binaria, True, [1, 3, 5, 7, 9], 7)
check_test(ricerca_binaria, False, [1, 3, 5], 4)
check_test(ricerca_binaria, False, [], 4)
check_test(ricerca_binaria, True, [2], 2)
check_test(ricerca_binaria, True, list(range(0, 2000, 2)), 1998)
check_test(somma_annidata, 15, [1, [2, [3, 4]], [], 5])
check_test(somma_annidata, 0, [[], [[]]])
check_test(somma_annidata, 3, [[[[[3]]]]])
check_test(profondita, 1, [1, 2])
check_test(profondita, 3, [1, [2, [3]]])
check_test(profondita, 1, [])
check_test(profondita, 3, [[[]]])
check_test(profondita, 4, [1, [2], [[3, [4]], 5]])
check_test(togli_doppie, 'abca', 'aabbbcaa')
check_test(togli_doppie, '', '')
check_test(togli_doppie, 'x', 'xxxx')
check_test(e_ordinata, True, [1, 2, 2, 5])
check_test(e_ordinata, False, [3, 1])
check_test(e_ordinata, True, [])
check_test(e_ordinata, False, [1, 2, 3, 0])
check_test(altezza, 3, A1)
check_test(altezza, 0, None)
check_test(altezza, 4, A2)
check_test(conta_foglie, 3, A1)
check_test(conta_foglie, 0, None)
check_test(conta_foglie, 1, A2)

check_test(conta_somma, 2, [1, 2, 3], 3)
check_test(conta_somma, 1, [], 0)
check_test(conta_somma, 0, [2, 4, 6], 5)
check_test(conta_somma, 6, [1, 1, 1, 1], 2)
check_test(conta_somma, 2, [5, -5], 0)
check_test(permutazioni, ['abc', 'acb', 'bac', 'bca', 'cab', 'cba'], 'abc')
check_test(permutazioni, [''], '')
check_test(len, 120, permutazioni('abcde') or [])
check_test(combinazioni, [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]], [1, 2, 3, 4], 2)
check_test(combinazioni, [[]], [1, 2], 0)
check_test(combinazioni, [], [1, 2], 3)
check_test(combinazioni, [[5, 6, 7]], [5, 6, 7], 3)
check_test(parentesi, ['(())', '()()'], 2)
check_test(parentesi, [''], 0)
check_test(parentesi, ['((()))', '(()())', '(())()', '()(())', '()()()'], 3)
check_test(conta_percorsi, 3, ['...', '...'])
check_test(conta_percorsi, 1, ['.#', '..'])
check_test(conta_percorsi, 0, ['.#', '#.'])
check_test(conta_percorsi, 2, ['...', '.#.', '...'])
