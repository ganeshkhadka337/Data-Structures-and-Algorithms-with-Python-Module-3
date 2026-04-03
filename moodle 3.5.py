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

    def remove(self, index):
        # 1. Check bounds FIRST. 
        # If the list is empty (size 0), any index is out of bounds.
        if index < 0 or index >= self.size:
            raise ValueError("Index out of bounds")

        target = self.head

        # 2. Case: Remove the Head (index 0)
        if index == 0:
            target = self.head
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            else:
                self.tail = None  # List becomes empty

        # 3. Case: Remove the Tail (index == size - 1)
        elif index == self.size - 1:
            target = self.tail
            self.tail = self.tail.prev
            if self.tail:
                self.tail.next = None
            else:
                self.head = None

        # 4. Case: Remove from the middle
        else:
            for _ in range(index):
                target = target.next
            
            before_node = target.prev
            after_node = target.next
            
            before_node.next = after_node
            after_node.prev = before_node

        self.size -= 1
        return target.value

    def __str__(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.value))
            curr = curr.next
        label = "element" if self.size == 1 else "elements"
        return f"<DoublyLinkedList ({self.size} {label}): [{', '.join(elements)}]>"