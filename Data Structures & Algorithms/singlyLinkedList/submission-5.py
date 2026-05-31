'''
Singly Linked List
Neetcode's approach - Sentinel Node
'''
from typing import List

class Node:
    def __init__(self, val, next = None):
        self.val = val
        self.next = next

class LinkedList:
    def __init__(self):
        # ..Neetcode's approach - sentinel nodes
        self.head = Node(-1) # dummy / sentinel node
        self.tail = self.head
        self.length = 0

    def is_empty(self) -> bool:
        return self.length == 0

    def get(self, idx: int) -> int:
        # ..bcoz we're using sentinel nodes
        curr = self.head.next
        i = 0
        while curr:
            if i == idx:
                return curr.val
            i += 1
            curr = curr.next
        # ..default
        return -1

    def insertHead(self, val: int) -> None:
        # ..create node
        node = Node(val)
        node.next = self.head.next
        self.head.next = node
        # ..handle one edge case
        # ..1. what if inserting at the last node
        if not node.next:
            self.tail = node

    def insertTail(self, val: int) -> None:
        # ..handle one edge case
        # ..1. if list is empty
        self.tail.next = Node(val)
        self.tail = self.tail.next

    def getValues(self) -> List[int]:
        res: List[int] = []
        # ..since sentinel node
        curr = self.head.next
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res

    def remove(self, idx: int) -> bool:
        i = 0
        curr = self.head
        # ..takes care of 2 edge cases
        # ..1. index out of bounds
        # ..2. empty list
        while i < idx and curr:
            # ..move the curr node to node before target node
            i += 1
            curr = curr.next
        
        # ..remove the node ahed of curr
        if curr and curr.next:
            # ..edge case - if removing last node
            if curr.next == self.tail:
                self.tail = curr
            # ..all other scenarios - remove
            curr.next = curr.next.next
            # ..finally
            self.length -= 1
            return True
        # ..default
        return False
