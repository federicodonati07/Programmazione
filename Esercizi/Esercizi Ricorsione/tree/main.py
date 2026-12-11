"""scrivere una funziona somma_livello(root, k) ricorsiva o che usi funzioni ricorsive top_level che data la radice di un albero binario contenente numeri interi, definito secondo la classe nel file BinaryTree, 
restituisce la somma di tutti i nodi dell'albero che si trovano al livello k"""

import tree

def somma_livello(root, k):
    if root == None:
        return 0
    
    if k == 0:
        return root.value

    return somma_livello(root.left, k-1) + somma_livello(root.right, k-1)


def _altezza(root):
    if root.left is None and root.right is None:
        return 0
    
    if root.left is not None:
        alt_left = _altezza(root.left)
    else:
        alt_left = 0
    
    if root.right is not None:
        alt_right = _altezza(root.right)
    else:
        alt_right = 0
        
    return 1+max(alt_left, alt_right)    
    
def altezza(root):
    result = set()
    
    if root is None:
        return result
    
    result.add(_altezza(root))
    if root.left is not None:
        result = result.union(altezza(root.left))
        
    if root.right is not None:
        result = result.union(altezza(root.right))
        
    return result


albero = tree.BinaryTree.fromList(
    [1, [2, None, None],
        [3, [4, None, None],
         [5, None, None]]]
)


print(somma_livello(albero, 2))
print(altezza(albero))