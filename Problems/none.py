from collections import deque
from Graph.Graph import Graph

def none(graph: Graph):
    result, path = shortest_path_excluding_red(graph, graph.source, graph.target)
    return result
    
def shortest_path_excluding_red(graph: Graph, s: Graph.Vertex, t: Graph.Vertex):
    if s.value not in graph.vertices or t.value not in graph.vertices:
        return -1, []
    
    if t.value in graph.vertices[s.value].adjacent_vertices:
        return 1, [s.value, t.value]

    queue = deque([(s.value, [s.value], 0)]) 
    visited = set([s.value])
    
    while queue:
        current, path, path_length = queue.popleft()
        
        for neighbor_key in graph.vertices[current].adjacent_vertices:
            neighbor = graph.vertices[neighbor_key]

            if neighbor_key == t.value:
                return path_length + 1, path + [neighbor_key]

            if neighbor_key not in visited and not neighbor.is_red:
                visited.add(neighbor_key)
                queue.append((neighbor_key, path + [neighbor_key], path_length + 1))
    
    return -1, []  