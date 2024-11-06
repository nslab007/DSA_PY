import json
from typing import List


class MaxPriorityQueue():
    def __init__(self, max_capacity:int) -> None:
        self.___heap = [None] * (max_capacity + 1)
        self.___n: int = 0


    def describe(self) -> any:
        contents = []
        for value in self.___heap:
            contents.append({"content": str(value)})
        
        graph = {
            "kind": {"grid": True},
            "rows": [{"columns": contents}]
        }
        jsonValue = json.dumps(graph)
        return jsonValue


    def printMaxHeap(self) -> None:
        out_text = ""
        for x in self.___heap:
            out_text += " " + str(x) 
        print("content = ", out_text)
    

    def is_empty(self) -> bool:
        return self.___n == 0


    def size(self) -> int:
        return self.___n;


    def insert(self, x: int) -> None:
        if self.___n == len(self.___heap) - 1:
            self.___resize(len(self.___heap) * 2)

        self.___n += 1
        self.___heap[self.___n] = x
        self.___swim(self.___n)


    """ Bottom up reheapify """
    def ___swim(self, k: int):
        while k > 1 and self.___heap[k // 2] < self.___heap[k]:
            temp = self.___heap[k]
            self.___heap[k] = self.___heap[k // 2]
            self.___heap[k // 2] = temp
            k = k // 2

    
    def ___resize(self, new_size: int) -> None:
        temp = [None] * (new_size + 1)
        for i in range(0, len(self.___heap)):
            temp[i] = self.___heap[i]

        self.___heap = temp

        

    

    









max_pq = MaxPriorityQueue(3);

print("size = ", str(max_pq.size()))

max_pq.insert(4)
max_pq.insert(5)
max_pq.insert(2)
max_pq.insert(6)
max_pq.insert(1)
max_pq.insert(3)
max_pq.insert(4)

print("size = ", str(max_pq.size()))
max_pq.printMaxHeap()