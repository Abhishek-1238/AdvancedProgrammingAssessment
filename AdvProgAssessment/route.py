from graph import Graph
from datastructures import DeliveryQueue
from storage import save_json

#Route class to start making deliver routes
class RoutePlanner:

    def __init__(self):

        self.graph = Graph()
        self.queue = DeliveryQueue()
        self.priority_queue = DeliveryQueue()
        self.locations = []

    def add_location(self, location):

        self.locations.append(location)
        self.graph.add_vertex(location)

    def add_route(self, start, end, distance):

        self.graph.add_edge(start, end, distance)

    def display_network(self):

        self.graph.display()

    def add_delivery(self, package, priority= False):
        if priority:
            self.priority_queue.enqueue(package)
            print(package, "added as PRIORITY delivery")
        else:
            self.queue.enqueue(package)
            print(package, "added as NORMAL delivery")


#added priority packages
    def process_delivery(self):

        if self.priority_queue.items:
            package = self.priority_queue.dequeue()
            print("Delivering PRIORITY:", package)

        elif self.queue.items:
            package = self.queue.dequeue()
            print("Delivering NORMAL:", package)

        else:
            print("No deliveries available.")


    #saving routes in json file
    def save_routes(self, filename):

        save_json(filename, self.graph.edges)