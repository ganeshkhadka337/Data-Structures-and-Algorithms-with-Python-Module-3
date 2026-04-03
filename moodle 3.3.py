class ListNode:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, data):
        new_node = ListNode(data)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def remove(self, index):
        if index < 0 or index >= self.size:
            raise ValueError("Index out of bounds")

        removed_node = None

        # Case 1: Remove Head
        if index == 0:
            removed_node = self.head
            self.head = self.head.next
            if self.size == 1:
                self.tail = None
        
        # Case 2: Remove Middle or Tail
        else:
            prev = self.head
            for _ in range(index - 1):
                prev = prev.next
            
            removed_node = prev.next
            prev.next = removed_node.next
            
            # Update tail if the last node was removed
            if index == self.size - 1:
                self.tail = prev

        self.size -= 1
        return removed_node.data

    def __str__(self):
        # This matches the 'Odotettu' (Expected) format in your screenshot
        nodes = []
        curr = self.head
        while curr:
            nodes.append(str(curr.data))
            curr = curr.next
        return f"<SinglyLinkedList ({self.size} elements): [" + ", ".join(nodes) + "]>"