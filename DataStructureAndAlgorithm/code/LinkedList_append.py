class Node:
    def __init__(self, data):
        self.data= data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last_node = self.head
        while(last_node.next):
            last_node = last_node.next
        last_node.next = new_node
        
    def prepend(self, data):
        next_node = self.head
        self.head = Node(data)
        self.head.next = next_node
            
    def display(self):
        current_node = self.head
        while current_node:
            print(current_node.data, end=' -> ')
            current_node = current_node.next
        print('None')
        
    def insert(self, idx, data):
        insert_node = Node(data)
        if not self.head:
            self.head = insert_node
        else:
            last_node = self.head
            for i in range(idx -1):
                last_node = last_node.next
            insert_node.next = last_node.next
            last_node.next = insert_node

    def remove(self, idx):
        if self.head is None:
            print('This list is empty')
            return
        if idx == 0:
            self.head = self.head.next
            return
        current = self.head
        current_position = 0
        while current is not None and current_position < (idx -1):
            current = current.next
            current_position += 1
        if current is None or current.next is None:
            print('Idx out of boundary')
            return
        current.next = current.next.next    
            
        
# list = LinkedList()
# list.append(1)
# list.append(2)
# list.append(3)
# list.prepend(0)
# list.insert(0,5)
# list.remove(2)
# list.display()