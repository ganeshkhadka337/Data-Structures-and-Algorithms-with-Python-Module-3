class ListNode():
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f'<ListNode: {self.data}>'

class SinglyLinkedList():
    def __init__(self):
        self._head = None

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        return f'<SinglyLinkedList: [{values.lstrip(", ")}]>'

    def append(self, value):
        """Append a value to the end of the list"""
        node = ListNode(value)
        if not self._head:
            self._head = node
        else:
            current_node = self._head
            while current_node.next is not None:
                current_node = current_node.next
            current_node.next = node

    def pop(self):
        """
        Removes the last element from the list and returns the data it contains. 
        If the list is empty it should return None.
        """
        # Case 1: List is empty
        if not self._head:
            return None

        # Case 2: List has only one node
        if self._head.next is None:
            data = self._head.data
            node_to_remove = self._head
            self._head = None
            del node_to_remove # Use del statement as instructed
            return data

        # Case 3: The rest of cases (locate the second to last node)
        current_node = self._head
        # Iterate until we reach the node before the last node
        while current_node.next.next is not None:
            current_node = current_node.next

        # Change the "next" pointer of the second to last node
        last_node = current_node.next
        data = last_node.data
        current_node.next = None
        
        # Explicitly remove the node variable
        del last_node
        
        return data