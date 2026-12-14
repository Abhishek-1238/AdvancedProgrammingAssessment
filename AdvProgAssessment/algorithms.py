#Bubble sort algorithm
def bubble_sort(routes):

    n = len(routes)

    for i in range(n):

        for j in range(n - i - 1):

            if routes[j] > routes[j + 1]:

                routes[j], routes[j + 1] = routes[j + 1], routes[j]

    return routes


#Linear search
def linear_search(routes, target):

    for route in routes:

        if route == target:
            return route

    return None


#Recursive count
def recursive_count(graph, node, visited=None):

    if visited is None:
        visited = set()

    visited.add(node)

    total = 1

    for neighbour, distance in graph[node]:

        if neighbour not in visited:

            total += recursive_count(graph, neighbour, visited)

    return total