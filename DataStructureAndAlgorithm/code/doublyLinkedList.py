class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
class DoublyLinkedlist:
    def __init__(self):
        self.head = None
        
    def append(self, data):
        append_node = Node(data)
        if not self.head:
            self.head = append_node
            return
        last_node = self.head
        while(last_node.next):
            last_node = last_node.next
        last_node.next = append_node
        append_node.prev = last_node
        
    def prepend(self,data):
        prepend_node = Node(data)
        if not self.head:
            self.head = prepend_node
            return 
        self.head.prev = prepend_node
        prepend_node.next = self.head
        self.head = prepend_node
        
    def display(self):
        current_node = self.head
        while(current_node):
            print(current_node.data, end="->")
            current_node = current_node.next
            
        print("None")
        
        
# dlist = DoublyLinkedlist()
# dlist.append(1)
# dlist.append(2)
# dlist.append(3)
# dlist.append(4)
# dlist.prepend(5)
# dlist.display()
        
    