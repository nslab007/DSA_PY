import json
from typing import TypeVar, Generic, Optional, Dict, Any, Tuple, List

# Define a type variable
T = TypeVar('T')


class TreeNode(Generic[T]):
    def __init__(self, value: T, left: Optional["TreeNode"], right: Optional["TreeNode"]):
        self.value = value
        self.left = left
        self.right = right
    
    def __describe(self, is_root: bool = True, parent_id: Optional[str] = None) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        nodes = [{"id": str(self.value), "label": str(self.value), "color": "green"}]
        edges = []

        if self.left:
            left_nodes, left_edges = self.left.__describe(False, str(self.value))
            nodes.extend(left_nodes)
            edges.extend(left_edges)

        if self.right:
            right_nodes, right_edges = self.right.__describe(False, str(self.value))
            nodes.extend(right_nodes)
            edges.extend(right_edges)

        # Define the edge to this node if it has a parent
        if parent_id is not None:
            edges.append({"from": parent_id, "to": str(self.value), "color": "red"})

        # If it is the root node, return the complete graph structure
        if is_root:
            graph = {
                "kind": {"graph": True},
                "nodes": nodes,
                "edges": edges
            }
            return [graph, None]
        
        return nodes, edges


    """
    Describe will produce json  used by Debug Visualizer
    """
    def describe(self) -> str: 
        descript = self.__describe(True, None)
        json_data = json.dumps(descript[0])
        return json_data
    