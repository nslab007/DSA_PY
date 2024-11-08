


import json

def describe(heap) -> any:
    contents = []
    for value in heap:
        contents.append({"content": str(value)})
    
    graph = {
        "kind": {"grid": True},
        "rows": [{"columns": contents}]
    }
    jsonValue = json.dumps(graph)
    return jsonValue