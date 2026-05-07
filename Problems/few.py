from collections import defaultdict
from dataclasses import dataclass, field
import heapq
import sys
from Graph.Graph import Graph

# This implementation of Dijkstra's shortest path Algorithm is taken from W3Schools (https://www.w3schools.com/dsa/dsa_algo_graphs_dijkstra.php).
def dijkstra(graph: Graph):
    #consider using dataclass with order=True
    # https://docs.python.org/3/library/dataclasses.html#dataclasses.dataclass
    class PriorityQueueItem:
        def __init__(self, vertex: Graph.Vertex, distance: int):
            self.vertex = vertex
            self.distance = distance

        def __lt__(self, other):
            return self.distance < other.distance
        
        def __iter__(self):
            return iter((self.distance, self.vertex))
    
    queue = []
    heapq.heappush(queue, PriorityQueueItem(graph.source, 0))
    
    parent = defaultdict(lambda: None)
    
    dist = defaultdict(lambda: sys.maxsize)
    dist[graph.source.value] = 0
    
    while queue:
        current_distance, current_vertex = heapq.heappop(queue)

        if current_distance > dist[current_vertex.value]:
            continue
        
        # Iterate over all adjacent vertices to current vertex
        for adjacent_vertex_value in current_vertex.adjacent_vertices:
            
            weight = graph.edges[current_vertex.value][adjacent_vertex_value]
        
            adjacent_vertex = graph.vertices[adjacent_vertex_value] 
            new_distance = current_distance + weight
            
            if new_distance < dist[adjacent_vertex_value]:
                dist[adjacent_vertex_value] = new_distance
                parent[adjacent_vertex_value] = current_vertex
                heapq.heappush(queue, PriorityQueueItem(adjacent_vertex, new_distance))
    
    return dist, parent

# call dijkstra
def few(graph, none_res):
    if none_res > 0 and not graph.source.is_red and not graph.target.is_red:
        return 0
    
    dist, parents = dijkstra(graph)
    l = dist[graph.target.value]

    if l == sys.maxsize:
        return -1
    
    return l