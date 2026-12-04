# -*- coding: utf-8 -*-
import testlib
import os
import sys
import ast
from testlib import my_print, COL

############ check that you have renamed the file as program.py   ###########
if not os.path.isfile('program.py'):
    print(  'ATTENZIONE: salvare program.vuoto.py con nome program.py')
    sys.exit(0)
#############################################################################

import program

#############################################################################
#### Mettete DEBUG=True per attivare la stack trace completa degli errori ###
DEBUG = True
#DEBUG = False
#############################################################################

################################################################################
# --- IL CODICE SORGENTE DI SEGUITO È ESCLUSIVAMENTE PER EFFETTUARE I TEST --- #
# ------- L'uso delle funzioni seguenti nel vostro programma è vietato --------#
################################################################################


def test_personal_data_entry(run=True):
    assert program.nome      != 'NOME', f"{COL['YELLOW']}ERRORE: Indica il tuo NOME in program.py{COL['RST']}"
    assert program.cognome   != 'COGNOME', f"{COL['YELLOW']}ERRORE: Indica il tuo COGNOME in program.py{COL['RST']}"
    assert program.matricola != 'MATRICOLA', f"{COL['YELLOW']}ERRORE: Indica il tuo NUMERO DI MATRICOLA in program.py{COL['RST']}"
    print(f'{COL["GREEN"]}Informazioni studente: {program.nome} {program.cognome} {program.matricola}{COL["RST"]}')
    return 1e-9

###############################################################################

def is_recursive_ok():
    '''Vero se ex3 è ricorsiva, oppure chiama direttamente una funzione top-level ricorsiva.'''
    with open('program.py', encoding='utf8') as f:
        tree = ast.parse(f.read())
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}

    def chiamate(nodo):
        return {c.func.id for c in ast.walk(nodo)
                if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)}

    def ricorsiva(nome):
        return nome in chiamate(funcs[nome])

    if 'ex3' not in funcs:
        return False
    if ricorsiva('ex3'):
        return True
    return any(c in funcs and c != 'ex3' and ricorsiva(c) for c in chiamate(funcs['ex3']))


def do_test_ex3(dirin, K, extensions, expected):
    if not is_recursive_ok():
        my_print('[ERROR] La funzione deve essere ricorsiva / The function must be recursive.')
        return 0
    res = program.ex3(dirin, K, extensions)
    if res != expected:
        my_print(f'''{'*'*50}\n[ERROR] Il dizionario ritornato è sbagliato! / The returned dictionary is incorrect.\nReturned={res}\nexpected={expected}\n{'*'*50}''')
        return 0
    return 1.5


def test_ex3_1(run=True):
    '''
    dirin = ex3/t1
    K = 2
    extensions = ['txt', 'pdf']
    '''
    return do_test_ex3('ex3/t1', 2, ['txt', 'pdf'],
                       {'ex3/t1': 5, 'ex3/t1/sub1': 3})


def test_ex3_2(run=True):
    '''
    dirin = ex3/t2
    K = 1
    extensions = ['txt']
    '''
    return do_test_ex3('ex3/t2', 1, ['txt'],
                       {'ex3/t2': 6, 'ex3/t2/a': 4})


def test_ex3_3(run=True):
    '''
    dirin = ex3/t3
    K = 0
    extensions = ['txt']
    '''
    return do_test_ex3('ex3/t3', 0, ['txt'],
                       {'ex3/t3': 2, 'ex3/t3/l1': 2, 'ex3/t3/l1/l2': 1, 'ex3/t3/l1/l2/l3': 1})


def test_ex3_4(run=True):
    '''
    dirin = ex3/t1
    K = 0
    extensions = ['doc']
    '''
    return do_test_ex3('ex3/t1', 0, ['doc'],
                       {'ex3/t1': 1, 'ex3/t1/sub1': 1})

################################################################################

tests = [
    # TO RUN ONLY SOME OF THE TESTS, comment any of the following entries
    # PER DISATTIVARE ALCUNI TEST, commentare gli elementi seguenti
    test_ex3_1, test_ex3_2, test_ex3_3, test_ex3_4,   # OK
    test_personal_data_entry,
]


if __name__ == '__main__':
    if test_personal_data_entry() < 0:
        print(f"{COL['RED']}PERSONAL INFO MISSING. PLEASE FILL THE INITIAL VARS WITH YOUR NAME SURNAME AND STUDENT_ID{COL['RST']}")
        sys.exit()
    testlib.runtests(   tests,
                        verbose=True,
                        logfile='grade.csv',
                        stack_trace=DEBUG)
################################################################################
