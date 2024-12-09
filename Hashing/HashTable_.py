
class HashNode:
    def __init__(self, key: int, value: str, next_: 'HashNode' = None):
        self.key = key # key should be a generic type 
        self.value = value # key should be a generic type 
        self.next = next_

class HashTable:
    def __init__(self, size: int = 10):
        self.___size = 0
        self.___numOfBuckets = size
        self.___buckets: list[HashNode] = [None] * size

    
    def size(self) -> int:
        return self.___size

    
    def is_empty(self) -> bool:
        return self.___size == 0


    """ O(1) """
    def put(self, key: int, value: str) -> None:
        bucket_index = self.___hash_function(key=key)
        head: HashNode = self.___buckets[bucket_index]

        """This while loop will handle replacement case: is the same key is passed twice"""
        while head is not None:
            if head.key == key:
                head.value = value # replacement
                return
            head = head.next

        """if theres is no replacement, bring back the head pointer to the bucket content"""
        head = self.___buckets[bucket_index]
        new_hash_node = HashNode(key, value, head)
        self.___buckets[bucket_index] = new_hash_node

        """increment the item counter"""
        self.___size += 1
 


    """ O(1) """
    def get(self, key: int) -> str:
        if key < 0:
            raise ValueError("Invalid index")
        bucket_index = self.___hash_function(key=key)
        head = self.___buckets[bucket_index]
        while head is not None:
            if head.key == key:
                return head.value
            head = head.next

        return None


    """ O(1) """
    def remove(self, key: int) -> str:
        bucket_index = self.___hash_function(key=key)
        head = self.___buckets[bucket_index]

        if head is None:
            return None
        if head.key == key:
            temp = head.value
            head = head.next
            self.___size -= 1
            self.___buckets[bucket_index] = head
            return temp

        previous = head
        current = head.next

        while current is not None:
            if current.key == key:
                previous.next = current.next
                self.___size -= 1
                return current.value
            previous = current
            current = previous.next

        return None


    """ Modular hash function """
    def ___hash_function(self, key: int) -> int:
        bucket_index = key % self.___numOfBuckets
        return bucket_index

    
    def print(self) -> None:
        print("--------->")
        for i in range(0, len(self.___buckets)):
            kvp = self.___buckets[i]
            temp = kvp
            while temp is not None:
                print("key: ", temp.key,", value: ", temp.value, ", bucket index: ", str(i))
                temp = temp.next
        
        print("size: ", self.size())




print(" ---------------------PUT----------------")

hash_table = HashTable(10)
hash_table.put(105, "John")
hash_table.put(21, "Tom")
hash_table.put(31, "Sana") # Collision with 21
hash_table.print()


hash_table.put(31, "Nasa") # replacement
hash_table.print()


print(" ---------------------GET----------------")
print ("-21 got: ",hash_table.get(21))
print ("-41 got: ",hash_table.get(41))

print(" ---------------------DELETE----------------")

print ("-remove 41 got: ",hash_table.remove(41))
print ("-remove 27 got: ",hash_table.remove(27))

print ("-remove 31 got: ",hash_table.remove(31))
hash_table.print()

print ("-remove 21 got: ",hash_table.remove(21))

hash_table.print()


