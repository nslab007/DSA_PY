


class Graph:
    def __init__(self, nodes: int) -> None:
        self.___adjacent_matrix = [
            [0] * nodes for _ in range(nodes)
        ]

    # without direction  between vertices, 
    #   we have to add link from both vertices
    def add_edge_undirected(self, u: int, v: int): 
        self.___adjacent_matrix[u][v] = 1
        self.___adjacent_matrix[v][u] = 1


    def print(self):
        for r in self.___adjacent_matrix:
            print(r)
        
    




"""

Test section

"""

graph = Graph(4)
graph.add_edge_undirected(0, 1)
graph.add_edge_undirected(1, 2)
graph.add_edge_undirected(2, 3)
graph.add_edge_undirected(3, 0)



graph.print()

