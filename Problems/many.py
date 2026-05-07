from collections import defaultdict, deque

from Graph.Graph import Graph
from Graph.graph_reader import create_graph

def max_red_path_directed_acyclic(graph: Graph) -> int:
    def topological_sort_from_source(graph: Graph) -> list[str]:
        """
        Returns a topological ordering of the vertices in the graph,
        starting from the source vertex.
        """
        visited: set[str] = set()
        ordering: list[str] = []

        def dfs(vertex: str):
            if vertex in visited:
                return
            visited.add(vertex)
            for neighbor in graph.adjacent_vertices(vertex):
                dfs(neighbor)
            ordering.append(vertex)

        dfs(graph.source.value)
        ordering.reverse()
        return ordering

    # our "opt" array. distance from source vertex to given vertex
    distance_to: dict[str, int] = defaultdict(lambda: -1)
    distance_to[graph.source.value] = 1 if graph.source.is_red else 0

    ordering = topological_sort_from_source(graph)

    # iterate through the vertices in topological order
    for vertex in ordering:
        for neighbor_value in graph.adjacent_vertices(vertex):
            # update the distance from source to neighbor
            neighbor_is_red = graph.vertices[neighbor_value].is_red
            extra_distance = 1 if neighbor_is_red else 0
            distance_to[neighbor_value] = max(
                distance_to[neighbor_value],
                distance_to[vertex] + extra_distance,
            )

    # return the distance from source to target
    return distance_to[graph.target.value]

def max_red_path_undirected_acyclic(graph: Graph) -> int:
    visited = {graph.source.value}
    queue = deque([(graph.source.value, 1 if graph.source.is_red else 0)])
    # bfs
    while queue:
        vertex, current_distance_from_source = queue.popleft()
        for neighbor_value in graph.adjacent_vertices(vertex):
            if neighbor_value in visited:
                continue
            is_red = graph.vertices[neighbor_value].is_red
            new_distance = current_distance_from_source + 1 if is_red else 0
            queue.append((neighbor_value, new_distance))
            visited.add(neighbor_value)
            if neighbor_value == graph.target.value:
                return new_distance
    return -1

def find_many(graph: Graph) -> int|None:
    """
    Find the path with the most red vertices.
    """

    if graph.is_cyclic():
        return None

    if graph.R() == 0:
        return 0

    if graph.is_directed:
        result = max_red_path_directed_acyclic(graph)
    else:
        result = max_red_path_undirected_acyclic(graph)

    return result


if __name__ == '__main__':
    # test topological sort on input
    g = create_graph("many_sample_dag.in", "./test_files")
    print(max_red_path_directed_acyclic(g))
