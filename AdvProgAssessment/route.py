from graph import Graph
from datastructures import DeliveryQueue
from storage import save_json, load_json 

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

        routes = []

        for start, neighbours in self.graph.edges.items():
            for end, distance in neighbours:
                routes.append({"from": start, "to": end, "distance": distance})

        data = {"version": 1,
                "locations": list(self.graph.edges),
                "routes": routes}

        save_json(filename, data)

    #loading routes: the current network only changes if the whole file is valid
    def load_routes(self, filename):

        try:
            data = load_json(filename)
            loaded = RoutePlanner()

            if "version" in data:
                if data["version"] != 1:
                    raise ValueError("Unsupported file version")
                locations = data["locations"]
                routes = [(r["from"], r["to"], r["distance"])
                          for r in data["routes"]]
            else:
                #files saved by the original system
                locations = list(data)
                routes = [(start, end, distance)
                          for start, neighbours in data.items()
                          for end, distance in neighbours]

            if not isinstance(locations, list):
                raise ValueError("Locations must be a list")

            for location in locations:
                loaded.add_location(location)

            for start, end, distance in routes:
                loaded.add_route(start, end, distance)

        except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
            print("Could not load routes:", error)
            return False

        self.graph = loaded.graph
        self.locations = loaded.locations
        return True
