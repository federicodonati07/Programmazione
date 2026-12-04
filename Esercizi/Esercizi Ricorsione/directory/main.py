import os

def ex4_helper(path, result):
    items = os.listdir(path)
    for item in items:
        item_full_path = f"{path}/{item}" 
        if os.path.isfile(item_full_path):
            result.append(item_full_path)
            
        else:
            ex4_helper(item_full_path, result)

def ex4(path):
    res = []
    ex4_helper(path, res)
    return res
    
    
print(ex4("esame_ex3/ex3"))
