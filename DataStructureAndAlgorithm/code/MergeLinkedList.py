# This is an input class. Do not edit.
class LinkedList:
    def __init__(self, value):
        self.value = value
        self.next = None
        
def displayLinkedList(node):
    while(node):
        print(node.value, end=' -> ')
        node = node.next 
    print('None')
    


def mergingLinkedLists(linkedListOne, linkedListTwo):
    # Write your code here.
    node1Length = 0
    node2Length = 0
    node1 = linkedListOne
    node2 = linkedListTwo
    node11 = linkedListOne
    node22 = linkedListTwo
    startNode = None
    isPrevSame = 0
    while node11:
        node1Length += 1
        node11 = node11.next
    while node22:
        node2Length += 1
        node22 = node22.next
        
    if node1Length > node2Length:
        for i in range(node1Length - node2Length):
            node1 = node1.next
    if node2Length > node1Length:
        for i in range(node2Length - node1Length):
            node2 = node2.next
            
    while node1:
        if node1.value == node2.value:
            print('True')
            if isPrevSame == 0:
                startNode = node1
                isPrevSame = 1
        else:
            print('False')
            startNode = None
            isPrevSame = 0
        node1 = node1.next
        node2 = node2.next 
        
    return startNode

l1 = LinkedList(2)
l1.next = LinkedList(3)
l1.next.next = LinkedList(5)
l1.next.next.next = LinkedList(1)
l1.next.next.next.next = LinkedList(4)

l2 = LinkedList(8)
l2.next = LinkedList(7)
l2.next.next = LinkedList(1)
l2.next.next.next = LinkedList(4)

displayLinkedList(mergingLinkedLists(l1, l2))




