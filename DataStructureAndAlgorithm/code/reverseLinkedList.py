from  LinkedList_append import *
from doublyLinkedList import *




def reverseLinkedList(head):
    if not head:
        print('This is an empty list')
        return
    previous = None
    current = head
    print(current.data)
    
    while(current):
        next_node = current.next 
        current.next = previous 
        previous = current
        current = next_node            
    return previous
    

        
        
        
        
        
        
llist = LinkedList()
llist.append(1)
llist.append(2)
llist.append(3)
llist.append(4)
reversed_node = reverseLinkedList(llist.head)

while(reversed_node):
    print(reversed_node.data, end=' -> ')
    reversed_node = reversed_node.next
print(Node)

#print(llist.head.data)
