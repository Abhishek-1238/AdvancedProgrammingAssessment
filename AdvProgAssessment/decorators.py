#Importing time library
import time

#Adding time decorator
def timer(function):

    def wrapper(*args, **kwargs):

        start = time.time()

        result = function(*args, **kwargs)

        print("Time:", time.time() - start)

        return result

    return wrapper