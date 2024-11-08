import json
from typing import Generic, List, Optional, Tuple, TypeVar, Dict, Any





def __describe(node, is_root: bool = True, parent_id: Optional[str] = None) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    nodes = [{"id": str(node.value), "label": str(node.value), "color": "green"}]
    edges = []

    if node.left:
        left_nodes, left_edges = __describe(node.left, False, str(node.value))
        nodes.extend(left_nodes)
        edges.extend(left_edges)

    if node.right:
        right_nodes, right_edges = __describe(node.right, False, str(node.value))
        nodes.extend(right_nodes)
        edges.extend(right_edges)

    # Define the edge to this node if it has a parent
    if parent_id is not None:
        edges.append({"from": parent_id, "to": str(node.value), "color": "red"})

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
def describe(node) -> str: 
    descript = __describe(node, True, None)
    json_data = json.dumps(descript[0])
    return json_data