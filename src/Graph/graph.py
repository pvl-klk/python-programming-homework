class Graph:
    def __init__(self, directed: bool = False) -> None:
        self.adjacency_list: dict[str, list[str]] = {}
        self.directed: bool = directed
        self.vertices: set[str] = set()
    
    def add_edge(self, vertex_1: str, vertex_2: str):
        if vertex_1 not in self.adjacency_list:
            self.adjacency_list[vertex_1] = []
        self.adjacency_list[vertex_1].append(vertex_2)
        self.vertices.add(vertex_1)
        self.vertices.add(vertex_2)
        
        if vertex_2 not in self.adjacency_list:
            self.adjacency_list[vertex_2] = []
        
        if not self.directed:
            self.adjacency_list[vertex_2].append(vertex_1)
    
    def add_vertex(self, vertex: str):
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []
        self.vertices.add(vertex)
