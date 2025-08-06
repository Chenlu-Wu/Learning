class Stack:
    def __init__(self):
        self.array = []
        self.length = 0
        
    def peek(self):
        if self.length:
            print(self.array[-1])
            return self.array[-1]
        print('None')
        return None
    
    def push(self,value):
        self.array.append(value)
        self.length += 1
        
    def pop(self):
        if self.length == 0:
            return None
        self.array.pop()
        
    
    def display(self):
        print(self.array)
        
testStack = Stack()
testStack.push('Google')
testStack.push('Udemy')
testStack.push('Coursera')

# testStack.pop()
# testStack.peek()

testStack.display()
        