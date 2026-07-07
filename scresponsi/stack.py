class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.height = 1

    def print_stack(self):
        temp = self.top
        while temp is not None:
            print("^")
            print(temp.value)
            temp = temp.next

    def push(self, value):
        new_node = Node(value)
        if self.height == 0:
            self.top = new_node
        else:
            new_node.next = self.top
            self.top = new_node
        self.height += 1
        return True

    def pop(self):
        if self.height == 0:
            return None
        temp = self.top
        self.top = self.top.next
        temp.next = None
        self.height -= 1
        return temp

    def sisip_stack(self, value, i):
        new_Node = Node(value)
        temp = self.top
        if i == 0:
            new_Node.next = self.top
            self.top = new_Node
            return
        elif i >= self.height:
            self.push(value)
            return
        else:
            while i - 1:
                temp = temp.next
                i -= 1
            new_Node.next = temp.next
            temp.next = new_Node
        self.height += 1


my_stack = Stack()
my_stack.push(1)
my_stack.push(2)
my_stack.push(3)
my_stack.sisip_stack(20,4)
my_stack.print_stack()
print(my_stack.top.value)
