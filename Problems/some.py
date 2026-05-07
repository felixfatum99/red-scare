from typing import TypeAlias
from Graph.graph_reader import create_graph
from Graph.Graph import *
import os

def some(graph: Graph, solved_by_many: bool|None = None) -> bool|None:
    if (solved_by_many != None): # It is solved by many in cases where it is undirected asyclical graph
        return solved_by_many
    if (graph.is_directed): # NP-Hard for directed graphs
        return None


    Neighbors: TypeAlias = dict[Graph.Vertex, dict[Graph.Vertex, int]]

    def create_flow_capacity(red: Graph.Vertex) -> tuple[Graph.Vertex, Graph.Vertex, Neighbors]:
        capacity_to_neighbor: dict[Graph.Vertex, dict[Graph.Vertex, int]] = dict()
        new_source = Graph.Vertex("S'")
        new_drain = Graph.Vertex("T'")

        capacity_to_neighbor[new_source] = dict()
        capacity_to_neighbor[new_drain] = dict()

        for vertex in graph.vertices.values():
            capacity_to_neighbor[vertex] = dict()
        for vertex in graph.vertices.values():
            for neighbor in vertex.adjacent_vertices:
                capacity_to_neighbor[vertex][graph.get_vertex(neighbor)] = 1
                capacity_to_neighbor[graph.get_vertex(neighbor)][vertex] = 1

        capacity_to_neighbor[red][new_drain] = 2
        capacity_to_neighbor[new_drain][red] = 0
        capacity_to_neighbor[new_source][graph.source] = 1
        capacity_to_neighbor[graph.source][new_source] = 0
        capacity_to_neighbor[new_source][graph.target] = 1
        capacity_to_neighbor[graph.target][new_source] = 0

        return (new_source, new_drain, capacity_to_neighbor)

    def Augment(s: Graph.Vertex, d: Graph.Vertex, capacities: Neighbors, visited: set[Graph.Vertex]|None = None) -> bool:
        if visited == None:
            visited = set()

        if (s == d):
            return True
        visited.add(s)
        for n, c in capacities[s].items():
            if (n in visited):
                continue
            if (c == 0):
                continue
            
            
            capacities[s][n] -= 1
            capacities[n][s] += 1
            if (not Augment(n, d, capacities, visited)):
                capacities[s][n] += 1
                capacities[n][s] -= 1
                continue
            return True

        return False

    for red_vertex in graph.red_vertices:
        s, d, capacity = create_flow_capacity(red_vertex)
        a1 = Augment(s, d, capacity)
        a2 = Augment(s, d, capacity)
        if (a1 and a2): ## If we can augment twice, a solution has been found
            return True
    # Fell through meaning no solution found for any red vertex
    return False

if (__name__ == "__main__"):
    g = create_graph("common-1-3500.txt")
    print(some(g))

    # # assert(not some(create_graph("some_test_1.txt", "./test_files")))
    # # assert(some(create_graph("some_test_2.txt", "./test_files")))
    # _some = Some()
    for file_name in os.listdir("data"):
        if os.path.isfile(f"./data/{file_name}") and file_name.endswith('.txt'): 
            # file_name = "common-1-5757.txt"
            
            # his_some = _some.run(file_name)
            # print("works on his some")
            graph = create_graph(file_name)
            my_some = some(graph)
            # print(f"File: {file_name}, mine: {my_some}, his: {his_some}")
            # assert(my_some == his_some)
            if (my_some != his_some):
                print(f"File: {file_name}, mine: {my_some}, his: {his_some}")
            # print(f"My some: {my_some} for graph {file_name}")
            # print(f"My some: {my_some}, His some: {his_some}")
            # assert(my_some == his_some)