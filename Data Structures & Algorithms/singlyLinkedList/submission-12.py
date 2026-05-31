from typing import List

class Node:
    def __init__(self, val, next = None):
        self.val = val
        self.next= next

class LinkedList:
    
    def __init__(self):
        self.head = Node(-1)
        self.tail = self.head
        self.length = 0
    
    def get(self, index: int) -> int:        
        i = 0
        curr = self.head.next
        while curr:
            if i == index:
                return curr.val
            i += 1
            curr = curr.next
        return -1 # index out of bounds or list is empty
        

    def insertHead(self, val: int) -> None:
        node = Node(val)
        node.next = self.head.next
        self.head.next = node
        if not node.next:
            self.tail = node
        

    def insertTail(self, val: int) -> None:
        self.tail.next = Node(val)
        self.tail = self.tail.next
        

    def remove(self, index: int) -> bool:
        i = 0
        curr = self.head
        # 2 guards to take care of out of bounds and list being empty
        while i < index and curr:
            i += 1
            curr = curr.next
        if curr and curr.next:
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next
            self.length -= 1
            return True
        return False
        

    def getValues(self) -> List[int]:
        res: List[int] = []
        curr = self.head.next
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res
        
