


import json

def describe(array_input: list[any]) -> any:
    contents = []
    for value in array_input:
        contents.append({"content": str(value)})
    
    graph = {
        "kind": {"grid": True},
        "rows": [{"columns": contents}]
    }
    jsonValue = json.dumps(graph)
    return jsonValue