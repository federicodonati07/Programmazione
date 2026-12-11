#!/usr/bin/env python

"""
funzione che calcola il massimo di un n-ary tree
funzione che somma i valori di n-ary tree
funzione se il tree è bilanciato -> quando per ogni nodo l'altezza dell'albero destro è uguale all'altezza dell'albero sinistro


"""

from NaryTree import NaryTree
from balanced import balanced_tree
from unbalanced import unbalanced_tree


def _max_nary(children,res):
    if not children:
        return res
    
    for el in children:
        res.append(el.value)
        
        res = _max_nary(el.children, res)
        
    return res
    
    
def max_nary(root):
    if not root:
        return 0
    
    res = [root.value]
    aux = _max_nary(root.children, res)
    maximum = max(aux)
    return maximum
    

def _sum_nary(children, res):
    if not children:
        return res
    
    for el in children:
        res.append(el.value)
        res = _sum_nary(el.children, res)
        
    return res
    
    
def sum_nary(root):
    if not root:
        return 0
    
    res = [root.value]
    aux = _sum_nary(root.children, res)
    tot = 0
    for el in aux:
        tot += el
        
    return tot


def height(node):
    if not node or not node.children:
        return 0
    return 1+max(height(child) for child in node.children)

def _check_children(children):
    for child in children:
        if not is_balanced(child):
            return False

    return True

def is_balanced(root):
    if not root or not root.children:
        return True
    
    if len(root.children) >= 2:
        if height(root.children[0]) != height(root.children[-1]):
            return False
        
    return _check_children(root.children)
    


print(max_nary(balanced_tree))
print(max_nary(unbalanced_tree))
print(sum_nary(balanced_tree))
print(sum_nary(unbalanced_tree))
print(is_balanced(balanced_tree))
print(is_balanced(unbalanced_tree))
    

