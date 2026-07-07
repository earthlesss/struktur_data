class Graph:
    def __init__(self):
        self.adj_list = {}

    def print_graph(self):
        print('\nkota saat ini = ')
        for vertex in self.adj_list:
            print(vertex, ':', self.adj_list[vertex])

    def add_vertex(self, vertex):
        if vertex not in self.adj_list.keys():
            self.adj_list[vertex] = {}
            return True
        return False

    def add_edge(self, v1, v2, jarak):
        if v1 in self.adj_list.keys() and v2 in self.adj_list.keys():
            self.adj_list[v1][v2] = jarak
            self.adj_list[v2][v1] = jarak
            return True
        return False

    # def add_edge(self, v1, v2, jarak):
    #     if v1 in self.adj_list.keys() and v2 in self.adj_list.keys():
    #         self.adj_list[v1].append(v2)
    #         self.adj_list[v2].append(v1)
    #         return True
    #     return False

graph = Graph()
graph.add_vertex(20)
graph.add_vertex(10)
graph.add_edge(10,20,10)
graph.print_graph()