from enum import Enum

class Graph:
    class Vertex:
        def __init__(self, v: str, is_red: bool = False) -> None:
            self.value = v
            self.adjacent_vertices: set[str] = set()   # the set of vertices that is connected to this vertex by an edge
            self.is_red = is_red   # whether this vertex is red or not
            
        def __repr__(self):
            return f"Vertex {self.value} -> {self.adjacent_vertices}"

    def __init__(self, V: int) -> None:
        """Initializes an empty graph with V vertices and 0 edges. param V the
        number of vertices.

        :param V: number of vertices
        :raises: ValueError if V < 0

        """
        if V < 0:
            raise ValueError("Number of vertices must be nonnegative")
        self.vertices: dict[str, Graph.Vertex] = { }
        self.red_vertices: list[Graph.Vertex] = []
        self.edges: dict[str, dict[str, int]] = { } # a dictionary that maps pairs of vertices to edges. str -> str -> int
        self._V = V  # number of vertices
        self._E = 0  # number of edges
        self.is_directed = False
        self.source = None
        self.target = None


    def V(self) -> int:
        """Returns the number of vertices in this graph.

        :returns: the number of vertices in this graph.

        """
        return self._V

    def E(self) -> int:
        """Returns the number of edges in this graph.

        :returns: the number of edges in this graph.

        """
        return self._E

    def R(self) -> int:
        """Returns the number of red vertices in this graph.
        """
        return len(self.red_vertices)
        
    class __NodeType(Enum):
        Normal = 0
        Source = 1
        Target = 2
    
    def add_vertex(self, v: str, is_red: bool, node_type: __NodeType) -> None:
        """
        Adds a vertex to the graph with value v, is_red to specify color.
        use node_type to specify if the node is a source or target node
        """
        vert = self.Vertex(v, is_red)
        if is_red:
            self.red_vertices.append(vert)
        self.vertices[v] = vert
        if node_type == self.__NodeType.Source.value:
            self.source = vert
        elif node_type == self.__NodeType.Target.value:
            self.target = vert

        self.edges[v] = { }

    def get_vertex(self, v: str) -> Vertex:
        return self.vertices[v]

    # note that this adds adjacent vertices to each others set og neighbors as strings so we need to find them in our original graph to work with them. 
    def add_edge(self, v1: str, v2: str, is_directed: bool) -> None:
        """
        Add an edge between vertices with key v1 and v2
        """
        self.vertices[v1].adjacent_vertices.add(v2)
        self.edges[v1][v2] = 1 if self.vertices[v2].is_red else 0
        
        if not is_directed:
            self.vertices[v2].adjacent_vertices.add(v1)
            self.edges[v2][v1] = 1 if self.vertices[v1].is_red else 0
        
        self._E += 1
    
    def adjacent_vertices(self, v: str) -> set[str]:
        return self.vertices[v].adjacent_vertices
    
    # This function and helper functions (is_cyclic_directed & is_cyclic_undirected) are inspired by:
    # https://www.geeksforgeeks.org/detect-cycle-in-a-graph/
    def is_cyclic(self) -> bool:
        visited = {v: False for v in self.vertices}

        # Directed graph cycle detection  
        if self.is_directed:
            rec_stack = {v: False for v in self.vertices}
            for v in self.vertices:
                if not visited[v]:
                    if self.is_cyclic_directed(v, visited, rec_stack):
                        return True
                    
        # Undirected graph cycle detection
        else:
            for v in self.vertices:
                if not visited[v]:
                    if self.is_cyclic_undirected(v, visited, None):
                        return True

    def is_cyclic_directed(self, v, visited, rec_stack):
        visited[v] = True
        rec_stack[v] = True
        
        for neighbor in self.vertices[v].adjacent_vertices:
            if not visited[neighbor]:
                if self.is_cyclic_directed(neighbor, visited, rec_stack):
                    return True
            elif rec_stack[neighbor]:
                return True
        
        rec_stack[v] = False
        return False

    def is_cyclic_undirected(self, v, visited, parent):
        visited[v] = True

        for neighbour in self.vertices[v].adjacent_vertices:
            # If the neighbor is not visited, do a DFS on it
            if not visited[neighbour]:  
                if self.is_cyclic_undirected(neighbour, visited, v):
                    return True
                
            # If the neighbor is visited and not the parent, cycle exists
            elif neighbour != parent:
                return True
            
        return False

if __name__ == '__main__':
    import random
    def is_adjacent(graph: Graph, v1: str, v2: str, directed: bool) -> bool:
        return v2 in graph.adjacent_vertices(v1) and (v1 in graph.adjacent_vertices(v2) or directed)

    for _ in range(100):
        v = random.randint(5, 100)
        e = random.randint(0, 50)

        g = Graph(v)

        for i in range(v):
            g.add_vertex(f"{i}", i%2 == 0, 0)
        assert(len(g.red_vertices) ==((v+1)//2))
        assert(len(g.vertices) == v)
        assert(v == g.V())
        assert(g.R() == ((v+1)//2))
        
        for i in range(e):
            v1 = str(random.randint(4, v)-1)
            v2 = str(random.randint(4, v)-1)
            g.add_edge(v1, v2, True)
        assert(sum(map(lambda d: len(d.values()), g.edges.values())) <= e)
        assert(g.E() == e)

        g.add_edge("0", "1", True)
        assert(is_adjacent(g, "0", "1", True))
        assert(is_adjacent(g, "1", "0", True) == False)

        g.add_edge("1", "2", False)
        assert(is_adjacent(g, "2", "1", False))
        assert(is_adjacent(g, "1", "2", False))