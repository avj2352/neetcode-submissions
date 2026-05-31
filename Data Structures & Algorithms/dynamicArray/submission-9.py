class DynamicArray:
    
    def __init__(self, capacity: int):
        self.size = 0
        self.capacity = capacity
        self.list = [None for x in range(capacity)]


    def get(self, i: int) -> int:
        if i >= self.capacity:
            return -1
        return self.list[i]


    def set(self, i: int, n: int) -> None:
        while i >= self.capacity:
            self.resize()
        self.list[i] =  n


    def pushback(self, n: int) -> None:
        if self.size == self.capacity:
            self.resize()
        self.list[self.size] = n
        self.size += 1


    def popback(self) -> int:
        if self.size > 0:
            self.size -= 1
        return self.list[self.size]
 

    def resize(self) -> None:
        self.capacity = 2 * self.capacity
        new_list = [None for x in range(self.capacity)]
        for i in range(self.size):
            new_list[i] = self.list[i]
        self.list = new_list


    def getSize(self) -> int:
        return self.size
        
    
    def getCapacity(self) -> int:
        return self.capacity
