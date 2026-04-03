class SinglyLinkedList:
    class Node:
        def __init__(self, value):
            self.value = value
            self.next = None
    
    def __init__(self):
        self.head = None
        self.tail = None
    
    def append(self, value):
        new_node = self.Node(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
    
    def pop(self):
        # 1. Handle empty list
        if not self.head:
            return None
        
        # Store the value to return
        value = self.tail.value
        
        # 2. Handle single node case
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            # 3. Find the second-to-last node
            current = self.head
            while current.next != self.tail:
                current = current.next
            
            # 4. Remove the tail node
            self.tail = current
            self.tail.next = None
        
        return value
    
    def __len__(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count
    
    def __str__(self):
        if not self.head:
            return f"<SinglyLinkedList (0 elements): []>"
        
        values = []
        current = self.head
        while current:
            values.append(str(current.value))
            current = current.next
        
        element_text = "elements" if len(values) != 1 else "element"
        return f"<SinglyLinkedList ({len(values)} {element_text}): [{', '.join(values)}]>"