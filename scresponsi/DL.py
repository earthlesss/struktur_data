class Node:
    def __init__(self,value):
        self.value = value
        self.next = None
        self.prev = None

class DL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.legth = 0 

    def print_DL(self):
        hed = self.head
        while hed is not None :
            print(hed.value, end=' <-> ')
            hed = hed.next
        print()

    def append_DL(self,value):
        new_Node = Node(value)
        if self.head is None:
            self.head = new_Node
            self.tail = new_Node
        else:
            self.tail.next = new_Node
            new_Node.prev = self.tail
            self.tail = new_Node
        self.legth += 1 

    def pop_DL(self):
        if self.legth == 0:
            return None
        tel = self.tail
        if self.legth == 1 :
            self.head = None
            self.tail = None
        else:   
            self.tail = self.tail.prev
            self.tail.next = None
            tel.prev = None
        self.legth -= 1  
        return tel

    def prepend_DL(self,value):
        new_Node = Node(value)
        if self.legth == 0:
            self.head = new_Node
            self.tail = new_Node
        else:
            new_Node.next = self.head
            self.head.prev = new_Node
            self.head = new_Node
        self.legth += 1
            
    def pop_first(self):
        if self.legth == 0 :
            return None
        temp = self.head
        if self.legth == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
            temp.next = None
        self.legth -= 1
        return temp
    
    def get_index(self,index):
        if index < 0 or index >= self.legth:
            return None
        if index < self.legth/2:
            temp = self.head
            for _ in range(index):
                temp = temp.next
        else:
            temp = self.tail
            for _ in range(self.legth - 1,index,-1):
                temp = temp.prev
        return temp

    def get_value(self,value):
        temp = self.head
        while temp is not None: 
            if temp.value == value:
                return temp
            temp = temp.next
        return None
    
    def remove_value(self,value):
        temp = self.get_value(value)
        print('nilai tertinggi = ',temp.value)
        if temp is None:
            return False

        if temp == self.head:
            self.pop_first()
        elif temp == self.tail:
            self.pop_DL()
        else:
            temp.prev.next = temp.next
            temp.next.prev = temp.prev
            temp.next = None
            temp.prev = None
            self.legth -= 1  
        return True

    def set_DL(self,index,value):
        no = self.get_index(index)
        if no : 
            no.value = value
            return True
        return False
    

    def insert_DL(self,index,value):
        if index < 0 or index > self.legth:  
            return None
        if index == 0:
            return self.prepend_DL(value)
        if index == self.legth:
            return self.append_DL(value)
        
        new_Node = Node(value)
        before = self.get_index(index - 1)
        after = before.next

        new_Node.next = after
        new_Node.prev = before
        before.next = new_Node
        after.prev = new_Node
        self.legth += 1


    def remove_DL(self,index):
        if index < 0 or index >= self.legth:
            return None
        if index == 0:
            return self.pop_first()
        if index == self.legth - 1:
            return self.pop_DL()
        
        temp = self.get_index(index)
        temp.next.prev = temp.prev
        temp.prev.next = temp.next
        temp.next = None
        temp.prev = None
        self.legth -= 1  
        
    
    def remove_langest(self):
        if self.head is None:
            return
        temp = self.head
        no = temp.value  
        while temp is not None:
            if temp.value > no:
                no = temp.value
            temp = temp.next
        self.remove_value(no)
    
    def ceklis(self):
        temp = self.head
        while temp:
            if isinstance(temp.value,list):
                print(temp.value[2])
                return 
            else:
                temp = temp.next


dl = DL()
dl.append_DL('bumi')
dl.append_DL(2)
dl.append_DL(2.41)
dl.append_DL(['bumi','yoga','santoso'])
dl.ceklis()
# dl.print_DL()