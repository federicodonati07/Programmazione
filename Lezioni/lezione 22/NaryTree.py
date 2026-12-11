class NaryTree:
    def __init__(self, value, children=None):
        self.value = value
        self.children = children if children is not None else []