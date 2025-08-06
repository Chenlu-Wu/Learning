class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        
class Queues:
    def __init__(self):
        self.first = None
        self.last = None
        self.length = 0
        
    def peek(self):
        if self.length == 0:
            return None
        print(self.first.value)
        return self.first
    
    def enqueues(self, value):
        newNode = Node(value)
        if self.length == 0:
            self.first = newNode
            self.last = newNode
        else:
            self.last.next = newNode
            self.last = self.last.next
        self.length += 1
        
    def dequeues(self):
        if self.length == 0:
            print('No element for dequeues')
            return
        if self.length == 1:
            self.last = None
        self.first = self.first.next
        self.length -= 1
        
    def display(self):
        node = self.first
        while node:
            print(node.value, end=' -> ')
            node = node.next
        print('None')
        
test = Queues()
test.enqueues('Chenlu')
test.enqueues('Jiujian')
test.enqueues('Selena')
test.enqueues('Dennis')
test.dequeues()
test.dequeues()

test.peek()
test.display()

        
        