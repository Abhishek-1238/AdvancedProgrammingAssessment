from graph import Graph
from datastructures import DeliveryQueue
from storage import save_json


class RoutePlanner:

    def __init__(self):

        self.graph = Graph()
        self.queue = DeliveryQueue()
        self.locations = []

    def add_location(self, location):

        self.locations.append(location)
        self.graph.add_vertex(location)

    def add_route(self, start, end, distance):

        self.graph.add_edge(start, end, distance)

    def display_network(self):

        self.graph.display()

    def add_delivery(self, package):

        self.queue.enqueue(package)

    def process_delivery(self):

        package = self.queue.dequeue()

        if package:
            print("Delivering", package)

    def save_routes(self, filename):

        save_json(filename, self.graph.edges)