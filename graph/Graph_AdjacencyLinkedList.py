""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(dossier_parent)

""" Importation for debug visualizer """




from LinkListNode import LinkedListNode



class Graph:
    def __init__(self, nodes: int) -> None:
        """
        Use the implementation of LinkedList as LinkedListNode is just a node of it
        And the first item will always be null => solution : implement Linked List
        """
        self.___adjacent_list = [LinkedListNode[int](value=None) for _ in range(nodes)]
        # for node in self.___adjacent_list:
        #     node = LinkedListNode[int]


    # without direction  between vertices, 
    #   we have to add link from both vertices
    def add_edge_undirected(self, u: int, v: int):
        k = self.___adjacent_list[u] 
        k.add_(value=v)
        l = self.___adjacent_list[v]
        l.add_(value=u)


    def print(self):
        i = 0
        for head_of_list in self.___adjacent_list:
            out_text = "[" + str(i) + "] = "
            temp = head_of_list
            while temp is not None:
                temp_value = ""
                if temp.value is not None:
                    temp_value = temp.value
                out_text += " -> " + str(temp_value)
                temp = temp.next
            print (out_text)
            i += 1


    def get_connections(self, entry_point: int) -> LinkedListNode[int]:
        if entry_point < 0 or entry_point > len(self.___adjacent_list) - 1:
            raise OverflowError("Index ot out found of the Adjacency List")
        
        return self.___adjacent_list[entry_point]
    
    def get_flatten_connections(self, entry_point: int) -> LinkedListNode[int]:
        if entry_point is None:
            return []
        if entry_point < 0 or entry_point > len(self.___adjacent_list) - 1:
            raise OverflowError("Index ot out found of the Adjacency List")
        
        out_array_flatten = []
        asked_connections = self.___adjacent_list[entry_point] # get the right linked list from the list of linked list
        temp = asked_connections
        while temp is not None:
            out_array_flatten.append(temp.value)
            temp = temp.next
        return out_array_flatten




"""

Test section


0 - 1
|   |
3 - 2

"""
os.system("clear")
graph = Graph(4)

graph.print()
print()

graph.add_edge_undirected(0, 1)
graph.print()
print()

graph.add_edge_undirected(1, 2)
graph.add_edge_undirected(2, 3)
graph.add_edge_undirected(3, 0)



graph.print()


print ("-----end of lib testing------")

