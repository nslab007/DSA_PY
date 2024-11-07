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

    def deleteMax(self) -> int | None :
        if len(self.___heap) == 1:
            return None
        max = self.___heap[1]
        self.___swap(1, self.___n)
        self.___n -= 1
        self.___sink(1)
        self.___heap[self.___n + 1] = None

        if (self.___n > 0 and self.___n == (len(self.___heap) - 1 ) // 4):
            self.___resize(len(self.___heap) // 2)

        return max


    def ___swap(self, a_index: int, b_index: int) -> None:
        temp = self.___heap[a_index]
        self.___heap[a_index] = self.___heap[b_index]
        self.___heap[b_index] = temp


    """ Top down reheapify """
    def ___sink(self, start_index: int) -> None:
        i = start_index

        while i * 2 <= self.___n:
            child_idx = i * 2

            if child_idx < self.___n and (self.___heap[child_idx] or 0) < (self.___heap[child_idx + 1] or 0):
                child_idx += 1 ## use the over child as this one one is lesser 
             
            if (self.___heap[i] or 0) >= (self.___heap[child_idx] or 0):
                break

            self.___swap(i, child_idx)
            i = child_idx


    """ Bottom up reheapify """
    def ___swim(self, k: int) -> None:
        while k > 1 and ((self.___heap[k // 2] or 0) < self.___heap[k]):
            temp = self.___heap[k]
            self.___heap[k] = self.___heap[k // 2]
            self.___heap[k // 2] = temp
            k = k // 2

    
    def ___resize(self, new_size: int) -> None:
        temp = [None] * (new_size + 1)
        for i in range(1, len(self.___heap)):
            if len(temp) > i:
                temp[i] = self.___heap[i]

        self.___heap = temp

        

    

    







""" insertion => bottom up reheapify"""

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


""" deletion => get max => top down reheapify """

max_pq2_deletion = MaxPriorityQueue(3);
max_pq2_deletion.insert(9)
max_pq2_deletion.insert(3)
max_pq2_deletion.insert(6)
max_pq2_deletion.insert(2)
max_pq2_deletion.insert(1)
max_pq2_deletion.insert(5)
max_pq2_deletion.insert(4)

print("max deleted = ", str(max_pq2_deletion.deleteMax()))
max_pq2_deletion.printMaxHeap()
print("max deleted = ", str(max_pq2_deletion.deleteMax()))
max_pq2_deletion.printMaxHeap()
print("max deleted = ", str(max_pq2_deletion.deleteMax()))
max_pq2_deletion.printMaxHeap()
print("max deleted = ", str(max_pq2_deletion.deleteMax()))
max_pq2_deletion.printMaxHeap()
print("max deleted = ", str(max_pq2_deletion.deleteMax()))
max_pq2_deletion.printMaxHeap()

