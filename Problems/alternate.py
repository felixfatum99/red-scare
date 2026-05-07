from collections import deque
from Graph.Graph import Graph
from Graph.graph_reader import create_graph

def alternate(graph: Graph):
    pathlength, path = shortest_path_alternating(graph, graph.source, graph.target) 
    return (pathlength>0)

def shortest_path_alternating(graph: Graph, s: Graph.Vertex, t: Graph.Vertex):
    if s.value not in graph.vertices or t.value not in graph.vertices:
        return -1, []
    
    if t.value in graph.vertices[s.value].adjacent_vertices and t.is_red != s.is_red:
        return 1, [s.value, t.value]

    queue = deque([(s.value, [s.value])]) 
    seen = set([s.value])
    
    while queue:
        current_key, path = queue.popleft()
        current = graph.vertices[current_key]
        
        for neighbor_key in current.adjacent_vertices:
            neighbor = graph.vertices[neighbor_key]

            if neighbor_key == t.value:
                return len(path), path + [neighbor_key]

            if (current.is_red != neighbor.is_red) and neighbor_key not in seen:
                seen.add(neighbor_key)
                queue.append((neighbor_key, path + [neighbor_key]))
    
    return -1, []  


PRINT_PATH = False
if __name__ == '__main__':
    graph = create_graph("alternate_test_1.txt", "./test_files")
    results_alternate = alternate(graph)
    print(results_alternate.pathlength,results_alternate.path)