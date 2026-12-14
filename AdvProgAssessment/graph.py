#Graph class to make routes
class Graph:

    def __init__(self):

        self.edges = {}

    def add_vertex(self, vertex):

        if vertex not in self.edges:
            self.edges[vertex] = []

    def add_edge(self, start, end, distance):

        self.edges[start].append((end, distance))

    def display(self):

        for node in self.edges:
            print(node, self.edges[node])

    #Defining depth first search to find efficient routes
    def dfs(self, start):

        visited = set()
        stack = [start]

        while stack:

            current = stack.pop()

            if current not in visited:

                visited.add(current)

                print(current)

                for neighbour, distance in self.edges[current]:

                    if neighbour not in visited:
                        stack.append(neighbour)