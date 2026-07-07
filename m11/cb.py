class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class LL:
    def __init__(self,value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
    
    def print_list(self):
        temp = self.head
        while temp != None :
            print(temp.value)
            temp = temp.next
    
    def append(self,value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True
    
    def get(self, index):
        if index < 0 or index >= self.length:
            return None
        temp = self.head
        for _ in range(index):
            temp = temp.next
        return temp

    def insert_sort(self):
        sorted_head = None
        current = self.head
        while current is not None:
            next_node = current.next
            if sorted_head is None or current.value < sorted_head.value:
                current.next = sorted_head
                sorted_head = current
            else:
                temp = sorted_head
                while (
                    temp.next is not None
                    and temp.next.value < current.value
                ):
                    temp = temp.next
                current.next = temp.next
                temp.next = current
            current = next_node
        self.head = sorted_head

    def descend_insert_sort(self):
        sorted_head = None
        current = self.head
        while current is not None:
            next_node = current.next
            if sorted_head is None or current.value > sorted_head.value:
                current.next = sorted_head
                sorted_head = current
            else:
                temp = sorted_head
                while (
                    temp.next is not None
                    and temp.next.value > current.value
                ):
                    temp = temp.next
                current.next = temp.next
                temp.next = current
            current = next_node
        self.head = sorted_head



ll = LL(1945)
ll.append(2007)
ll.append(2025)
ll.append(1985)
ll.append(1999)
ll.insert_sort()
ll.print_list()
print('-'*5)
ll.descend_insert_sort()
ll.print_list()