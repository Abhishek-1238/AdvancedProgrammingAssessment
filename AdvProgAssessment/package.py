#package class to store package information
class Package:

    def __init__(self, name, weight):

        self.name = name
        self.weight = weight

    def __str__(self):

        return self.name