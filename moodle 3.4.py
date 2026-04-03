class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def insert(self, index, value):
        if index < 0 or index > self.size:
            raise ValueError("Index out of bounds")

        new_node = Node(value)

        # Case 1: Insert at the beginning
        if index == 0:
            if self.head is None:
                self.head = new_node
                self.tail = new_node
            else:
                new_node.next = self.head
                self.head.prev = new_node
                self.head = new_node

        # Case 2: Insert at the end
        elif index == self.size:
            new_node.prev = self.tail
            if self.tail:
                self.tail.next = new_node
            self.tail = new_node

        # Case 3: Insert in the middle
        else:
            current = self.head
            for _ in range(index):
                current = current.next
            
            before_node = current.prev
            
            new_node.next = current
            new_node.prev = before_node
            
            before_node.next = new_node
            current.prev = new_node

        self.size += 1

    def __str__(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.value))
            curr = curr.next
        
        # This conditional logic handles the "element" vs "elements" test failure
        label = "element" if self.size == 1 else "elements"
        
        return f"<DoublyLinkedList ({self.size} {label}): [{', '.join(elements)}]>"