class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.bottom = None
        self.length = 0
        
    def peek(self):
        print(self.top.value)
        return self.top
    
    def push(self,value):
        newNode = Node(value)
        if self.top is None:
            self.top = newNode
            self.bottom = newNode
            self.length += 1
            return
        newNode.next = self.top
        self.top = newNode
        self.length += 1
        
    def pop(self):
        if self.top is not None:
            popped_node = self.top
            self.top = self.top.next
            self.length -= 1
            print(f'poped {popped_node.value}, now length is {self.length}')
            return popped_node
        self.bottom = None
        return None
    
    def display(self):
        node = self.top
        while(node):
            print(node.value, end=' -> ')
            node = node.next
        print('None')
        
testStack = Stack()
testStack.push('Google')
testStack.push('Udemy')
testStack.push('Coursera')

testStack.pop()
testStack.peek()

testStack.display()
        