import json
import time
import random
import sys

sys.setrecursionlimit(10000)

# Zad_1
class Node:
    """Węzeł drzewa binarnego"""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinaryTree:

    def __init__(self):
        self.root = None

    def set_root(self, key):
        self.root = Node(key)

    def _find_node(self, node, key):
        if node is None:
            return None
        if node.key == key:
            return node
        left_search = self._find_node(node.left, key)
        if left_search:
            return left_search
        return self._find_node(node.right, key)

    def add_child(self, parent_key, child_key, is_left=True):
        parent = self._find_node(self.root, parent_key)
        if parent:
            if is_left:
                if parent.left is None:
                    parent.left = Node(child_key)
                else:
                    print(f"Węzeł {parent_key} ma już lewe dziecko.")
            else:
                if parent.right is None:
                    parent.right = Node(child_key)
                else:
                    print(f"Węzeł {parent_key} ma już prawe dziecko.")
        else:
            print(f"Nie znaleziono węzła rodzica {parent_key}.")

    def _find_parent(self, node, key):
        if node is None:
            return None
        if (node.left and node.left.key == key) or (node.right and node.right.key == key):
            return node
        left_search = self._find_parent(node.left, key)
        if left_search:
            return left_search
        return self._find_parent(node.right, key)

    def delete_subtree(self, key):
        if self.root and self.root.key == key:
            self.root = None
            return

        parent = self._find_parent(self.root, key)
        if parent:
            if parent.left and parent.left.key == key:
                parent.left = None
            elif parent.right and parent.right.key == key:
                parent.right = None
        else:
            print(f"Węzeł {key} nie istnieje.")

    def display(self, node=None, prefix="", is_left=True, is_root=True):
        if is_root:
            node = self.root
            print("\nStruktura Drzewa:")

        if node.right:
            new_prefix = prefix + ("│   " if is_left and not is_root else "    ")
            self.display(node.right, new_prefix, False, False)

        connector = ""
        if not is_root:
            connector = "└── " if is_left else "┌── "

        print(prefix + connector + str(node.key))

        if node.left:
            new_prefix = prefix + ("    " if is_left and not is_root else "│   ")
            self.display(node.left, new_prefix, True, False)

    def _to_dict(self, node):
        if node is None:
            return None
        return {
            'key': node.key,
            'left': self._to_dict(node.left),
            'right': self._to_dict(node.right)
        }

    def _from_dict(self, d):
        if d is None:
            return None
        node = Node(d['key'])
        node.left = self._from_dict(d['left'])
        node.right = self._from_dict(d['right'])
        return node

    def save_to_json(self, filename):
        with open(filename, 'w') as f:
            json.dump(self._to_dict(self.root), f, indent=4)

    def load_from_json(self, filename):
        with open(filename, 'r') as f:
            data = json.load(f)
            self.root = self._from_dict(data)


# Zad_2
class BST(BinaryTree):

    def insert(self, key):
        z = Node(key)
        y = None
        x = self.root

        while x is not None:
            y = x
            if z.key < x.key:
                x = x.left
            else:
                x = x.right

        # parent(z) = y - w implementacji nie trzymam jawnie rodzica
        if y is None:
            self.root = z
        elif z.key < y.key:
            y.left = z
        else:
            y.right = z

    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, x, k):
        if x is None or x.key == k:
            return x
        if k < x.key:
            return self._search_recursive(x.left, k)
        else:
            return self._search_recursive(x.right, k)

    def delete(self, key):
        self.root = self._delete_node(self.root, key)

    def _delete_node(self, root, key):
        if root is None:
            return root

        if key < root.key:
            root.left = self._delete_node(root.left, key)
        elif key > root.key:
            root.right = self._delete_node(root.right, key)
        else:
            # Węzeł z jednym dzieckiem lub bez dzieci
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

            # Węzeł z dwoma dziećmi - szukanie następnika
            temp = self._min_value_node(root.right)
            root.key = temp.key
            root.right = self._delete_node(root.right, temp.key)

        return root

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    #Zad_4
    def preorder(self, node="start", result=None):
        if node == "start":
            node = self.root
        if result is None:
            result = []

        if node is not None:
            result.append(node.key)
            self.preorder(node.left, result)
            self.preorder(node.right, result)
        return result

    def inorder(self, node="start", result=None):
        if node == "start":
            node = self.root
        if result is None:
            result = []

        if node is not None:
            self.inorder(node.left, result)
            result.append(node.key)
            self.inorder(node.right, result)
        return result

    def postorder(self, node="start", result=None):
        if node == "start":
            node = self.root
        if result is None:
            result = []

        if node is not None:
            self.postorder(node.left, result)
            self.postorder(node.right, result)
            result.append(node.key)
        return result


if __name__ == "__main__":
    print("Zad1:")
    bt = BinaryTree()
    bt.set_root("A")
    bt.add_child("A", "B", is_left=True)
    bt.add_child("A", "C", is_left=False)
    bt.add_child("B", "D", is_left=True)
    bt.display()

    bt.save_to_json("tree.json")
    print("\nZapisano do pliku tree.json")

    print("Usuwanie poddrzewa:")
    bt.delete_subtree("B")
    bt.display()

    '''
    Zad1:

    Struktura Drzewa:
        ┌── C
    A
    │   └── B
    │       └── D

    Zapisano do pliku tree.json
    Usuwanie poddrzewa:

    Struktura Drzewa:
        ┌── C
    A
    '''

    print("\nZad2:")
    bst = BST()
    # wstawianie
    keys = [15, 6, 18, 3, 7, 17, 20, 2, 4, 13, 9]
    for k in keys:
        bst.insert(k)
    bst.display()

    # szukanie
    szukany = 17
    print(f"\nWyszukiwanie elementu {szukany}:", "Znaleziono" if bst.search(szukany) else "Brak")

    # usuwanie
    print("\nUsuwanie liścia (4):")
    bst.delete(4)
    bst.display()

    print("\nUsuwanie węzła z 1 dzieckiem (7):")
    bst.delete(7)
    bst.display()

    print("\nUsuwanie węzła z 2 dziećmi (15 - korzeń):")
    bst.delete(15)
    bst.display()

    '''
    Zad2:
    
    Struktura Drzewa:
            ┌── 20
        ┌── 18
        │   └── 17
    15
    │   │       ┌── 13
    │   │       │   └── 9
    │   │   ┌── 7
    │   └── 6
    │       │   ┌── 4
    │       └── 3
    │           └── 2
    
    Wyszukiwanie elementu 17: Znaleziono
    
    Usuwanie liścia (4):
    
    Struktura Drzewa:
            ┌── 20
        ┌── 18
        │   └── 17
    15
    │   │       ┌── 13
    │   │       │   └── 9
    │   │   ┌── 7
    │   └── 6
    │       └── 3
    │           └── 2
    
    Usuwanie węzła z 1 dzieckiem (7):
    
    Struktura Drzewa:
            ┌── 20
        ┌── 18
        │   └── 17
    15
    │   │   ┌── 13
    │   │   │   └── 9
    │   └── 6
    │       └── 3
    │           └── 2
    
    Usuwanie węzła z 2 dziećmi (15 - korzeń):
    
    Struktura Drzewa:
            ┌── 20
        ┌── 18
    17
    │   │   ┌── 13
    │   │   │   └── 9
    │   └── 6
    │       └── 3
    │           └── 2
    '''


    print('\nZad3:')
    print("Preorder:", bst.preorder())
    print("Inorder:", bst.inorder())
    print("Postorder:", bst.postorder())

    '''
    Zad3:
    Preorder: [17, 6, 3, 2, 13, 9, 18, 20]
    Inorder: [2, 3, 6, 9, 13, 17, 18, 20]
    Postorder: [2, 3, 9, 13, 6, 20, 18, 17]
    '''

    print("\nZad4: ")
    sizes = [100, 500, 1000, 5000, 10000]

    for n in sizes:
        bst = BST()
        data = [random.randint(1, n * 10) for _ in range(n)]

        # Czas wstawiania
        start = time.perf_counter()
        for val in data:
            bst.insert(val)
        time_insert = time.perf_counter() - start

        # Czas wyszukiwanuia
        search_target = data[-1]  # element z końca
        start = time.perf_counter()
        bst.search(search_target)
        time_search = time.perf_counter() - start

        # Czas przechodzenia - Inorder
        start = time.perf_counter()
        bst.inorder()
        time_inorder = time.perf_counter() - start

        print(f"Rozmiar N = {n}:")
        print(f"  Wstawianie: {time_insert:.6f} s")
        print(f"  Wyszukiwanie: {time_search:.7f} s")
        print(f"  Inorder:    {time_inorder:.6f} s")

'''
Zad4: 
Rozmiar N = 100:
  Wstawianie: 0.000379 s
  Wyszukiwanie: 0.0000031 s
  Inorder:    0.000038 s
Rozmiar N = 500:
  Wstawianie: 0.000865 s
  Wyszukiwanie: 0.0000038 s
  Inorder:    0.000200 s
Rozmiar N = 1000:
  Wstawianie: 0.001101 s
  Wyszukiwanie: 0.0000025 s
  Inorder:    0.000305 s
Rozmiar N = 5000:
  Wstawianie: 0.038555 s
  Wyszukiwanie: 0.0000029 s
  Inorder:    0.001430 s
Rozmiar N = 10000:
  Wstawianie: 0.014509 s
  Wyszukiwanie: 0.0000030 s
  Inorder:    0.002523 s
'''

'''
Wnioski zadanie 4:

1. Czas wstawiania:
   Dla drzew BST czas wstawiania n elementów powinien wynosić O(n log n). Gdy wylosowane dane ułożą się w sposób 
   niekorzystny (przypominający listę), czas może zbliżać się do O(n^2). W zadaniu na ogół obserwuje się wzrost szybszy
   niż liniowy wraz ze wzrostem N.

2. Czas pojedynczego wyszukiwania:
   Jest powiązany silnie z wysokością drzewa - O(h). W optymistycznym i średnim wypadku rośnie logarytmicznie w 
   stosunku do wielkości drzewa O(log n). Pomiary pokazują, że czas wyszukiwania dla dużych n - n=5000 liczony jest 
   w ułamkach milisekund, co pokazuje efektywność drzew BST.

3. Czas operacji inorder:
   Zgodnie z teorią, przejście całego drzewa wymaga odwiedzenia każdego węzła, co daje złożoność O(n). Wyniki 
   testu potwierdzają tę zależność - czas dla N=5000 jest ok. 5-10 razy dłuższy niż dla N=500/1000.
'''