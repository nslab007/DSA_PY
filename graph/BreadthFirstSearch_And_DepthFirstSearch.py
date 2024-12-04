
import os
from Graph_AdjacencyLinkedList import Graph
from MyQueue import MyQueue
from Stack import Stack


"""

Breadth First Search BFS
using QUEUE

"""

def bfs(graph: Graph, entry_point: int, vertices_count: int) -> None:
    out_text = ""
    queue = MyQueue[int]()
    
    visited = [False for _ in range(0, vertices_count)]
    print(visited) # debug

    queue.offer(value=entry_point)
    visited[entry_point] = True

    queue.print_() # debug

    while not queue.is_empty():
        v = queue.pull()       
        queue.print_() # debug 

        out_text += str(v) + " "

        linked_vertices = graph.get_flatten_connections(v)

        for c in linked_vertices:
            if c is not None and visited[c] == False:
                visited[c] = True
                queue.offer(c)
                queue.print_() # debug 

        queue.print_() # debug

    print ("BFS ", out_text)


"""

Depth First Search BFS
using STACK

"""


def dfs(graph: Graph, entry_point: int, vertices_count: int) -> None:

    out_text = ""
    stack = Stack[int]()

    visited = [False for _ in range(0, vertices_count)]

    stack.push(entry_point)
    stack.print_() # debug 
    while not stack.is_empty():
        v = stack.pop()
        stack.print_() # debug 


        if not visited[v]:
            visited[v] = True
            out_text += str(v) + " "

            linked_vertices = graph.get_flatten_connections(v)

            for l in linked_vertices:
                if l is not None and visited[l] == False:
                    stack.push(l)
                    stack.print_() # debug 

        stack.print_() # debug 

    print("DFS ", out_text)


""" this recursive implementation of mine is bad """
def dfs_recursive(graph: Graph, entry_point: int, vertices_count: int) -> None:
    visited = [False for _ in range(0, vertices_count)]
    out_text = ___dfs_recursive(graph=graph, entry_point=entry_point, vertices_count=vertices_count, visited=visited)
    print("DFS recursive : ", out_text)

def ___dfs_recursive(graph: Graph, entry_point: int, vertices_count: int, visited: list[bool]) -> str:
    if visited[entry_point] == True:
        return ""
    
    out_text = str(entry_point) + " "
    visited[entry_point] = True        

    linked_vertices = graph.get_flatten_connections(entry_point=entry_point)
    for l in linked_vertices:
        if l is None or visited[l] == True:
            continue
        
        l_inner = ___dfs_recursive(graph=graph, entry_point=l, vertices_count=vertices_count, visited=visited)

        out_text += l_inner + " "

    return out_text


"""

Test section


0 - 1
|   |
3 - 2 - 4

"""

os.system("clear")

graph = Graph(5)
graph.add_edge_undirected(0, 1)
graph.add_edge_undirected(1, 2)
graph.add_edge_undirected(2, 3)
graph.add_edge_undirected(3, 0)
graph.add_edge_undirected(2, 4)
graph.print()


bfs(graph=graph, entry_point=0, vertices_count=5)
        

dfs(graph=graph, entry_point=0, vertices_count=5)

dfs_recursive(graph=graph, entry_point=0, vertices_count=5)

