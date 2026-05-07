from collections import deque
from Graph.Graph import Graph
from Graph.graph_reader import create_graph
from collections import defaultdict

def some(graph: Graph):
    result = some_solver_edmund(graph, graph.source, graph.target)
    # if PRINT_AUG_GRAPH:
    #     print(g, ":", result[0], " | solution through r: ", result[1], " | graph: ", result[2])
    # else:
    #     print(g, ":", result[0], " | solution through r: ", result[1])
    return result[0] == 1

def some_solver_edmund(graph: Graph, s: Graph.Vertex, t: Graph.Vertex):
    if s.value not in graph.vertices or t.value not in graph.vertices:
        return -1, "na", []
    source = "source" #new s
    sink = "sink" #new t
    for r in graph.red_vertices:
        flowGraph = createFlowGraph(graph,s,t)
        flowGraph[r.value][sink] = 2
        totalFlow, augmentedgraph = flow(flowGraph, source, sink)
        if totalFlow == 2:
            return 1, r.value, augmentedgraph
        del(flowGraph)
    return -1, "na", []

#Creates a flow graph with capacity = 1 
def createFlowGraph(graph:Graph, s: Graph.Vertex, t: Graph.Vertex):
    flowGraph = defaultdict(lambda: defaultdict(int))
    edges = graph.edges
    for from_vertex in edges.keys():
        for to_vertex in edges[from_vertex].keys():
            flowGraph[from_vertex][to_vertex]=1
    flowGraph["source"][s.value] = 1
    flowGraph["source"][t.value] = 1
    return flowGraph

#from alesc exam assignment BSALPRS1KU
def BFS(graph, s, t):
    visited = set()
    queue = [(s, [s], 2)]
    visited.add(s)
    while queue:
        (node, curPath, curFlow) = queue.pop(0)
        for neighbour, capacity in graph[node].items():
            if neighbour not in visited and capacity > 0:
                flow = min(capacity, curFlow)
                visited.add(neighbour)
                queue.append((neighbour, curPath + [neighbour], flow))
                if neighbour == t:
                    return curPath + [neighbour], flow, visited
    return [], 0, visited

def flow(graph, source, sink):
    total_flow = 0
    path, flow, visited = BFS(graph, source, sink)
    while path:
        total_flow += flow
        graph = augment(graph, path, flow)
        path, flow, visited = BFS(graph, source, sink)
    return total_flow, graph

#from alesc exam assignment BSALPRS1KU
def augment(graph, path, flow):
    for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            graph[u][v] -= flow
            graph[v][u] += flow
    return graph

PRINT_AUG_GRAPH = False
if __name__ == '__main__':
    g = create_graph("common-1-3500.txt")
    print(some(g))