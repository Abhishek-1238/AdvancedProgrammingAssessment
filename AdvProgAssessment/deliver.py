#Delivery class to store deliveries
class Delivery:

    def __init__(self, destination):

        self.destination = destination
        self.completed = False

    def complete(self):

        self.completed = True