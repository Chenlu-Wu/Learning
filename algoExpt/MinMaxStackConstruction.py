
# Feel free to add new properties and methods to the class.
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class MinMaxStack:
    def __init__(self):
        self.top = None
        self.bottom = None
        self.length = 0
        self.minList = None
        self.maxList = None
        self.min = float('inf')
        self.max = float('inf') * (-1)
    def peek(self):
        # Write your code here.
        if self.length == 0:
            print("None node")
            return None
        print(self.top.value)
        return self.top

    def pop(self):
        # Write your code here.
        if self.length == 0:
            return None
        nodeHolder = self.top
        self.top = self.top.next
        self.length -= 1
        
        
        if nodeHolder.value == self.min:
            self.minList = self.minList.next
            self.min = self.minList.value if self.minList else float ('inf')
            
        if nodeHolder.value == self.max:
            self.maxList = self.maxList.next
            self.max = self.maxList.value if self.maxList else float ('-inf')
            
        if self.length == 0:
            self.bottom = None
        
        return nodeHolder.value
            

    def push(self, number):
        # Write your code here.
        newNode = Node(number)
        
        if self.top is None:
            self.top = newNode
            self.bottom = newNode
        else:
            newNode.next = self.top
            self.top = newNode
        self.length += 1
        
        if number >= self.max:
            maxNode = Node(number)
            maxNode.next = self.maxList
            self.maxList = maxNode 
            self.max = number
            
        if number <= self.min:
            minNode = Node(number)
            minNode.next = self.minList
            self.minList = minNode
            self.min = number

    def getMin(self):
        # Write your code here.
        return self.min
        

    def getMax(self):
        # Write your code here.
        return self.max
    
    def printStack(self):
        tempList = self.top
        length = self.length
        while length > 0:
            print(f"{tempList.value} ->")
            tempList = tempList.next
            length -= 1
        print ("none")
        
"""

# Feel free to add new properties and methods to the class.
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class MinMaxStack:
    def __init__(self):
        self.top = None
        self.bottom = None
        self.length = 0
        self.minList = None
        self.maxList = None
        self.min = float('inf')
        self.max = float('inf') * (-1)
    def peek(self):
        # Write your code here.
        if self.length == 0:
            print("None node")
            return None
        print(self.top.value)
        return self.top.value

    def pop(self):
        # Write your code here.
        if self.length == 0:
            return None
        if self.length == 1:
            self.bottom = None
        nodeHolder = self.top
        self.top = self.top.next
        self.length -= 1
        
        if self.length > 0:
        
            if nodeHolder.value == self.min:
                self.min = self.minList.next.value
                self.minList = self.minList.next
            if nodeHolder.value == self.max:
                self.max = self.maxList.next.value
                self.maxList = self.maxList.next

    def push(self, number):
        # Write your code here.
        newNode = Node(number)
        
        if self.top is None:
            self.top = newNode
            self.bottom = newNode
        newNode.next = self.top
        self.top = newNode
        self.length += 1
        
        if number >= self.max:
            self.max = number
            
            if self.maxList is None:
                self.maxList = newNode
            secondMaxNodeHolder = self.maxList
            self.maxList = newNode
            self.maxList.next = secondMaxNodeHolder
            
        if number <= self.min:
            self.min = number
            
            if self.minList is None:
                self.minList = newNode
            secondMinNodeHolder = self.minList
            self.minList = newNode
            self.minList.next = secondMinNodeHolder
            
        return        

    def getMin(self):
        # Write your code here.
        return self.min
        

    def getMax(self):
        # Write your code here.
        return self.max
"""

testStack = MinMaxStack()
#print(testStack.peek())
testStack.push(5)
testStack.push(8)
testStack.push(2)
testStack.push(6)
testStack.printStack()
testStack.peek()
print("Max is " + str(testStack.getMax()))
print("Min is " + str(testStack.getMin()))
'''
testStack.pop()
testStack.pop()
testStack.printStack()
testStack.peek()
print("Max is " + str(testStack.getMax()))
print("Min is " + str(testStack.getMin()))
'''