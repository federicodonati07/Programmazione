# -*- coding: utf-8 -*-
"""
grade.py - correttore della Simulazione Claude 5 (ricorsione).

    python grade.py              -> tutti i test
    python grade.py ex3          -> solo i test di ex3 (anche: ex1 ex4 ...)
    python grade.py --debug      -> mostra lo stack trace completo degli errori
    NO_COLOR=1 python grade.py   -> senza colori

Il punteggio di ogni test viene scritto anche in grade.csv.
"""
import ast
import copy
import os
import sys

import testlib
from testlib import verde, rosso, giallo, grassetto

if not os.path.isfile('program.py'):
    print('ATTENZIONE: lancia grade.py dalla cartella della simulazione, accanto a program.py')
    sys.exit(0)

import program
import tree

################################################################################
# ------- THE SOURCE CODE FROM THIS POINT FORWARD IS FOR TESTING ONLY -------- #
# --- IL CODICE SORGENTE DI SEGUITO È ESCLUSIVAMENTE PER EFFETTUARE I TEST --- #
# ------- L'uso delle funzioni seguenti nel vostro programma è vietato --------#
################################################################################

DEBUG = '--debug' in sys.argv    # oppure metti True per vedere sempre lo stack trace

PUNTI = {'ex1': 5, 'ex2': 6, 'ex3': 6, 'ex4': 6, 'ex5': 7}

sys.setrecursionlimit(3000)


def test_personal_data_entry():
    mancanti = [v for v, segnaposto in (('nome', 'NOME'), ('cognome', 'COGNOME'),
                                        ('matricola', 'MATRICOLA'))
                if getattr(program, v, segnaposto) == segnaposto]
    if mancanti:
        print(giallo(f'ERRORE: assegna in program.py le variabili: {", ".join(mancanti)}'))
        return False
    print(verde(f'Dati studente: {program.nome} {program.cognome} {program.matricola}'))
    return True


# ----------------------- controllo "è ricorsiva?" ---------------------------- #
# Stessa regola del correttore del corso (esame_ex3): exN è ricorsiva se chiama
# se stessa, oppure se chiama DIRETTAMENTE una funzione definita al primo livello
# di program.py che chiama se stessa. Le funzioni definite DENTRO exN non contano.

def _funzioni_top_level():
    with open('program.py', encoding='utf8') as f:
        albero = ast.parse(f.read())
    return {n.name: n for n in albero.body if isinstance(n, ast.FunctionDef)}


def _chiamate(nodo):
    return {c.func.id for c in ast.walk(nodo)
            if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}


def is_recursive_ok(nome):
    funcs = _funzioni_top_level()
    if nome not in funcs:
        return False
    def ricorsiva(n):
        return n in _chiamate(funcs[n])
    if ricorsiva(nome):
        return True
    return any(c in funcs and c != nome and ricorsiva(c) for c in _chiamate(funcs[nome]))


def _spiega_non_ricorsiva(nome):
    funcs = _funzioni_top_level()
    annidate = [n.name for n in ast.walk(funcs[nome])
                if isinstance(n, ast.FunctionDef) and n is not funcs[nome]] if nome in funcs else []
    righe = [f'{nome} NON è ricorsiva: all\'esame l\'esercizio vale 0 anche se il risultato è giusto.']
    if annidate:
        righe.append(f'Hai definito {annidate} DENTRO {nome}: le funzioni di appoggio vanno definite '
                     f'FUORI, al primo livello del file.')
    else:
        righe.append(f'{nome} deve chiamare se stessa, o chiamare una funzione top-level che chiama se stessa.')
    return '\n'.join(righe)


_controllate = {}

def _controlla_ricorsione(nome):
    if nome not in _controllate:
        _controllate[nome] = is_recursive_ok(nome)
    if not _controllate[nome]:
        raise testlib.TestFallito(giallo(_spiega_non_ricorsiva(nome)))


def _chiama(nome, *args):
    try:
        return getattr(program, nome)(*args)
    except RecursionError:
        raise testlib.TestFallito('RecursionError: la ricorsione non finisce mai.\n'
                                  '    Controlla il CASO BASE e che ogni chiamata ricorsiva riceva un '
                                  'problema PIÙ PICCOLO (convergenza).')


# % ----------------------------------- EX1 ------------------------- #

def do_test_ex1(codice, expected):
    res = _chiama('ex1', codice)
    if res is None:
        raise testlib.NotImplemented
    _controlla_ricorsione('ex1')
    testlib.check_val(res, expected, cosa=f'stringa restituita da ex1({codice!r})')
    return PUNTI['ex1'] / 4


def test_ex1_1():
    '''ex1('3a2bc') (l'esempio del testo)'''
    return do_test_ex1('3a2bc', 'aaabbc')

def test_ex1_2():
    '''ex1('ciao'): nessun numero'''
    return do_test_ex1('ciao', 'ciao')

def test_ex1_3():
    '''ex1('10a2b'): numeri con più cifre'''
    return do_test_ex1('10a2b', 'a' * 10 + 'bb')

def test_ex1_4():
    '''ex1('2 3!0z1.'): spazi, punteggiatura e uno zero'''
    return do_test_ex1('2 3!0z1.', '  !!!.')


# % ----------------------------------- EX2 ------------------------- #

def do_test_ex2(L, expected):
    originale = copy.deepcopy(L)
    res = _chiama('ex2', L)
    if res is None:
        raise testlib.NotImplemented
    _controlla_ricorsione('ex2')
    if L != originale:
        raise testlib.TestFallito(f'ex2 ha MODIFICATO la lista ricevuta!\n'
                                  f'    prima:  {originale}\n    dopo:   {L}')
    testlib.check_val(res, expected, cosa=f'somma pesata di {originale}')
    return PUNTI['ex2'] / 4


def test_ex2_1():
    '''ex2([1, [2, 3], 4]) (l'esempio del testo)'''
    return do_test_ex2([1, [2, 3], 4], 15)

def test_ex2_2():
    '''ex2([[1, [1]], 2]): tre livelli'''
    return do_test_ex2([[1, [1]], 2], 7)

def test_ex2_3():
    '''numeri negativi, liste vuote, profondità 4'''
    return do_test_ex2([-1, [[[-2, 5]]], [], [3, []]], 17)

def test_ex2_4():
    '''solo liste vuote tranne un numero molto in fondo'''
    return do_test_ex2([[], [[]], [[[10]]], []], 40)


# % ----------------------------------- EX3 ------------------------- #

T1 = [1, [2, None, None], [3, [4, None, None], [5, None, None]]]
T3 = [5, [3, None, [-2, None, None]], [10, [1, None, None], None]]
T4 = [8, [4, [2, [1, None, None], None], [6, [5, None, None], [7, None, None]]],
         [12, None, [15, [-3, [20, None, None], [0, None, None]], None]]]


def do_test_ex3(lista, expected):
    radice = tree.BinaryTree.fromList(lista) if lista else None
    prima = radice.toList() if radice else None
    res = _chiama('ex3', radice)
    if res is None:
        raise testlib.NotImplemented
    _controlla_ricorsione('ex3')
    if radice and radice.toList() != prima:
        raise testlib.TestFallito('ex3 ha MODIFICATO l\'albero ricevuto!')
    testlib.check_val(res, expected, cosa=f'lista delle somme radice-foglia per {lista}')
    return PUNTI['ex3'] / 4


def test_ex3_1():
    '''albero dell'esempio del testo'''
    return do_test_ex3(T1, [3, 8, 9])

def test_ex3_2():
    '''albero vuoto (None) e albero con un solo nodo'''
    if do_test_ex3(None, []) and do_test_ex3([7, None, None], [7]):
        return PUNTI['ex3'] / 4

def test_ex3_3():
    '''nodi con UN solo figlio (non sono foglie!)'''
    return do_test_ex3(T3, [6, 16])

def test_ex3_4():
    '''albero più grande con valori negativi e zero'''
    return do_test_ex3(T4, [15, 23, 25, 52, 32])


# % ----------------------------------- EX4 ------------------------- #

def do_test_ex4(dirin, expected):
    res = _chiama('ex4', dirin)
    if res is None:
        raise testlib.NotImplemented
    _controlla_ricorsione('ex4')
    testlib.check_val(res, expected, cosa=f'tupla (profondità, lista) per {dirin!r}')
    return PUNTI['ex4'] / 4


def test_ex4_1():
    '''ex4('ex4/t1') (l'esempio del testo)'''
    return do_test_ex4('ex4/t1', (2, ['ex4/t1/b/d/e.txt', 'ex4/t1/b/d/f.pdf']))

def test_ex4_2():
    '''ex4('ex4/t2'): solo file in dirin e una directory vuota'''
    return do_test_ex4('ex4/t2', (0, ['ex4/t2/x.py', 'ex4/t2/y.txt']))

def test_ex4_3():
    '''ex4('ex4/t3'): directory nascosta e directory vuote più profonde dei file'''
    return do_test_ex4('ex4/t3', (2, ['ex4/t3/altro/due/k.md', 'ex4/t3/uno/due/z.txt',
                                      'ex4/t3/uno/tre/w.txt']))

def test_ex4_4():
    '''ex4('ex4/t4'): nessun file, solo directory vuote'''
    return do_test_ex4('ex4/t4', (-1, []))


# % ----------------------------------- EX5 ------------------------- #

def do_test_ex5(monete, importo, expected):
    originale = list(monete)
    res = _chiama('ex5', monete, importo)
    if res is None:
        raise testlib.NotImplemented
    _controlla_ricorsione('ex5')
    if monete != originale:
        raise testlib.TestFallito(f'ex5 ha MODIFICATO la lista monete: prima {originale}, dopo {monete}')
    if isinstance(res, list) and all(isinstance(x, tuple) for x in res):
        visti = {tuple(sorted(x)) for x in res}
        if len(visti) < len(res):
            print(giallo('    ⚠ ci sono modi RIPETUTI (stesse monete in ordine diverso): '
                         'come fai a generare ogni modo una volta sola?'))
    testlib.check_val(res, expected, cosa=f'lista dei modi per ex5({originale}, {importo})')
    return PUNTI['ex5'] / 4


def test_ex5_1():
    '''ex5([1, 2, 5], 5) (l'esempio del testo)'''
    return do_test_ex5([1, 2, 5], 5, [(1, 1, 1, 1, 1), (2, 1, 1, 1), (2, 2, 1), (5,)])

def test_ex5_2():
    '''importo 0 e importo impossibile'''
    if do_test_ex5([3, 2], 0, [()]) and do_test_ex5([4, 6], 7, []):
        return PUNTI['ex5'] / 4

def test_ex5_3():
    '''ex5([6, 4, 9], 18): monete non ordinate'''
    return do_test_ex5([6, 4, 9], 18, [(6, 4, 4, 4), (6, 6, 6), (9, 9)])

def test_ex5_4():
    '''ex5([10, 3, 7, 1], 15): tanti modi'''
    return do_test_ex5([10, 3, 7, 1], 15, ATTESO_5_4)


ATTESO_5_4 = [(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1), (3, 3, 3, 1, 1, 1, 1, 1, 1), (3, 3, 3, 3, 1, 1, 1), (3, 3, 3, 3, 3), (7, 1, 1, 1, 1, 1, 1, 1, 1), (7, 3, 1, 1, 1, 1, 1), (7, 3, 3, 1, 1), (7, 7, 1), (10, 1, 1, 1, 1, 1), (10, 3, 1, 1)]

################################################################################

tests = [
    # PER DISATTIVARE ALCUNI TEST, commentare gli elementi seguenti
    test_ex1_1, test_ex1_2, test_ex1_3, test_ex1_4,
    test_ex2_1, test_ex2_2, test_ex2_3, test_ex2_4,
    test_ex3_1, test_ex3_2, test_ex3_3, test_ex3_4,
    test_ex4_1, test_ex4_2, test_ex4_3, test_ex4_4,
    test_ex5_1, test_ex5_2, test_ex5_3, test_ex5_4,
]


if __name__ == '__main__':
    if not test_personal_data_entry():
        print(rosso('DATI PERSONALI MANCANTI: completa nome, cognome e matricola in program.py'))
        sys.exit()
    scelte = [a for a in sys.argv[1:] if not a.startswith('--')]
    da_fare = [t for t in tests if not scelte or t.__name__.split('_')[1] in scelte]
    testlib.runtests(da_fare, {f: p for f, p in PUNTI.items()
                               if any(t.__name__.split('_')[1] == f for t in da_fare)},
                     logfile='grade.csv', stack_trace=DEBUG)
    print(f'Nome: {program.nome}   Cognome: {program.cognome}   Matricola: {program.matricola}')
################################################################################
