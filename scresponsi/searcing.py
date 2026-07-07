class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def BSF(self):
        current_node = self.root
        queue = []
        result = []
        queue.append(current_node)
        while len(queue) > 0 :
            current_node = queue.pop(0)
            result.append(current_node.value)
            if current_node.left is not None:
                queue.append(current_node.left)
            if current_node.right is not None:
                queue.append(current_node.right)
        return result

    def DFS_postorder(self):
        result = []
        def tranverse(current_node):
            if current_node.left is not None:
                tranverse(current_node.left)
            if current_node.right is not None:
                tranverse(current_node.right)
            result.append(current_node.value)
        tranverse(self.root)
        return result

    def DFS_inorder(self):
        result = []
        def tranverse(current_node):
            if current_node.left is not None:
                tranverse(current_node.left)
            result.append(current_node.value)
            if current_node.right is not None:
                tranverse(current_node.right)
        tranverse(self.root)
        return result

    def DfS_preorder(self):
        result = []
        def tranverse(current_node):
            result.append(current_node.value)
            if current_node.left is not None:
                tranverse(current_node.left)
            if current_node.right is not None:
                tranverse(current_node.right)
        tranverse(self.root)
        return result

    def insert(self, value):
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return True
        temp = self.root
        while True:
            if new_node.value == temp.value:
                return False
            if new_node.value < temp.value:
                if temp.left is None:
                    temp.left = new_node
                    return True
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return True
                temp = temp.right

    def find(self, value):
        temp = self.root
        while temp is not None:
            if value < temp.value:
                temp = temp.left
            elif value > temp.value:
                temp = temp.right
            else:
                return temp
        return False

    def contains(self, value):
        temp = self.root
        while temp is not None:
            if value < temp.value:
                temp = temp.left
            elif value > temp.value:
                temp = temp.right
            else:
                return True
        return False

    def delete(self, value):
        def delete_node(node, value):
            if node is None:
                return None
            if value < node.value:
                node.left = delete_node(node.left, value)
            elif value > node.value:
                node.right = delete_node(node.right, value)
            else:
                if node.left is None and node.right is None:
                    return None
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                min_val = self.min_value_node(node.right)
                node.value = min_val
                node.right = delete_node(node.right, min_val)
            return node
        self.root = delete_node(self.root, value)
        self.reconstruct()

    def reconstruct(self):
        values = []
        def inorder(n):
            if n:
                inorder(n.left)
                values.append(n.value)
                inorder(n.right)
        def build(arr):
            if not arr:
                return None
            mid = len(arr) // 2
            node = Node(arr[mid])
            node.left = build(arr[:mid])
            node.right = build(arr[mid+1:])
            return node
        inorder(self.root)
        self.root = build(values)


my_tree = BST()
my_tree.insert(47)
my_tree.insert(21)
my_tree.insert(76)
my_tree.insert(18)
my_tree.insert(27)
my_tree.insert(52)
my_tree.insert(82)
print(my_tree.BSF())
print(my_tree.DfS_preorder())
print(my_tree.DFS_postorder())
print(my_tree.DFS_inorder())