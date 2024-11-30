""" Importation for debug visualizer """
import sys
import os
dossier_parent = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(dossier_parent)

""" Importation for debug visualizer """




from LinkListNode import LinkedListNode



class Graph:
    def __init__(self, nodes: int) -> None:
        self.___adjacent_list = [LinkedListNode[int](value=None) for _ in range(nodes)]
        for node in self.___adjacent_list:
            node = LinkedListNode[int]


    # without direction  between vertices, 
    #   we have to add link from both vertices
    def add_edge_undirected(self, u: int, v: int):
        k = self.___adjacent_list[u] 
        k.add_(value=v)
        l = self.___adjacent_list[v]
        l.add_(value=u)


    def print(self):
        for r in self.___adjacent_list:
            print(r.next.next.value)
        
    




"""

Test section

"""

graph = Graph(4)
graph.add_edge_undirected(0, 1)
graph.add_edge_undirected(1, 2)
graph.add_edge_undirected(2, 3)
graph.add_edge_undirected(3, 0)



graph.print()

