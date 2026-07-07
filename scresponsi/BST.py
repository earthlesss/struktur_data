class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def preorder(self):
        self._preorder(self.root)

    def _preorder(self, node):
        if node is None:
            return
        print(node.value)
        self._preorder(node.left)
        self._preorder(node.right)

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

    def min_value_node(self, current_node):
        while current_node.left is not None:
            current_node = current_node.left
        return current_node.value

    def find_second_min(self, current_node):
        if current_node.left is None:
            return None
        while current_node.left is not None:
            parent = current_node
            current_node = current_node.left
        if current_node.right is not None:
            temp = current_node.right
            while temp.left is not None:
                temp = temp.left
            return temp.value
        return parent.value

    def MaxValue(self):
        if self.root is None:
            return None
        temp = self.root
        while temp.right:
            temp = temp.right
        return temp.value

    def AvarageValue(self):
        def helper(node):
            if node is None:
                return (0, 0)
            left_sum, left_count = helper(node.left)
            right_sum, right_count = helper(node.right)
            total = left_sum + right_sum + node.value
            count = left_count + right_count + 1
            return total, count

        total, count = helper(self.root)
        return total / count if count != 0 else 0

    def StdDev(self):
        def helper(node):
            if node is None:
                return (0, 0, 0)
            left_sum, left_sq, left_count = helper(node.left)
            right_sum, right_sq, right_count = helper(node.right)
            total_sum = left_sum + right_sum + node.value
            total_sq = left_sq + right_sq + (node.value ** 2)
            total_count = left_count + right_count + 1
            return (total_sum, total_sq, total_count)

        total_sum, total_sq, count = helper(self.root)
        if count == 0:
            return 0

        variance = (total_sq / count) - (total_sum / count) ** 2
        return variance ** 0.5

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
my_tree.preorder()