#Storing routes in json file
import json


def save_json(filename, data):

    with open(filename, "w") as file:

        json.dump(data, file)


def load_json(filename):

    with open(filename) as file:

        return json.load(file)