class DeliveryQueue:

    def __init__(self):

        self.items = []

    def enqueue(self, item):

        self.items.append(item)

    def dequeue(self):

        if len(self.items) == 0:
            return None

        return self.items.pop(0)


class UndoStack:

    def __init__(self):

        self.items = []

    def push(self, item):

        self.items.append(item)

    def pop(self):

        if self.items:
            return self.items.pop()