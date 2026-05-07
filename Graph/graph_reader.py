
# This file is for reading in graphs
from Graph.Graph import Graph
import os

# files = os.listdir('/data') # get all files in the data directory  NB: this also includes the readme. 

def create_graph(filename: str, folder: str|None = None) -> Graph:
    file = open(f"./data/{filename}") if not folder else open(f"./{folder}/{filename}")

    n, m, c = map(int, file.readline().strip().split())
    s, t = file.readline().strip().split()

    # Create graph
    graph = Graph(n)

    # Read vertices
    for _ in range(n):
        
        data = file.readline().strip()
        is_red = data[-1] == '*'
        name = data.split()[0]
        node_type = 0

        if (name == s):
            node_type = 1
        if (name == t):
            node_type = 2

        graph.add_vertex(name, is_red, node_type)

    # Read edges
    for _ in range(m):
        data = file.readline().strip().split()
        _from = data[0]
        _to = data[2]

        is_directed = (data[1][1] == '>')
        graph.is_directed = is_directed
        graph.add_edge(_from, _to, is_directed)

    return graph

if __name__ == "__main__":
    def is_adjacent(g: Graph, v1: str, v2: str, directed: bool = False):
        return v2 in g.adjacent_vertices(v1) and (directed or v1 in g.adjacent_vertices(v2))

    g = create_graph("common-1-20.txt")
    assert(g.V() == 20)
    assert(g.E() == 0)
    assert(g.R() == 9)
    assert(g.source == g["start"])
    assert(g.target == g["ender"])

    g = create_graph("wall-p-100.txt")
    assert(g.V() == 602)
    assert(g.E() == 701)
    assert(g.R() == 1)
    assert(is_adjacent(g, "126", "127"))
    assert(is_adjacent(g, "399", "404"))
    assert(not is_adjacent(g, "399", "405"))
    assert(g.source == g["7"])
    assert(g.target == g["0"])

    g = create_graph("ski-level5-2.txt")
    assert(g.V() == 26)
    assert(g.E() == 32)
    assert(g.R() == 5)
    assert(is_adjacent(g, "17", "23", True))
    assert(not is_adjacent(g, "23", "17", True))
    assert(g.source == g["0"])
    assert(g.target == g["27"])

    ## Check all files can be read by the method
    import os
    files = os.listdir("./data")
    for file in files:
        if (file == "README.md"):
            continue
        try:
            create_graph(file)
        except Exception as e:
            print(file)

def is_cyclic_tests():
    # true
    g = create_graph("wall-p-1.txt")
    x = g.isCyclic()
    if (x): 
        print("true") 
    else:
        print("false") 

    # false
    g = create_graph("P3.txt")
    x = g.isCyclic()
    if (x): 
        print("true") 
    else:
        print("false") 

    # false
    g = create_graph("ski-illustration.txt")
    x = g.isCyclic()
    if (x): 
        print("true") 
    else:
        print("false") 

    # false
    g = create_graph("increase-n8-1.txt")
    x = g.isCyclic()
    if (x): 
        print("true") 
    else:
        print("false") 