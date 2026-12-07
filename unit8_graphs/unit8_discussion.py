"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""
import graphlib
from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """
    # - Use a queue to manage traversal order.
    # Queues are used because they're FIFO so you can go in order to visit layer by layer
    order = deque([])
    frontierQueue = deque([start])

    # - Track visited nodes to prevent revisiting nodes.
    discoveredSet = {start}

    if start in graph.keys():
        while len(frontierQueue) > 0:
            currentVertex = frontierQueue.pop()
            order.append(currentVertex)

            # - Visit nodes level by level.
            # - Neighbors are added to the queue to keep track of the vertices that have been discovered by not yet visited
            for edge in graph.get(currentVertex, []):
                if edge not in discoveredSet:
                    frontierQueue.append(edge)
                    discoveredSet.add(edge)

    # BFS starts at the given vertex and then visits the other vertices level-by-level (aka distance 1, then 2, etc)
    # Depth-first starts at the given vertex and then completely goes down each adjacent path to visit each vertex

    # - Return the order in which nodes were visited.
    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    print("TODO: Create and display a graph.")

    print("...Creating a flight plan using an adjacency list")

    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    flightPlan = {
        "Los Angeles": ["Houston", "New York", "Miami"],
        "Houston": ["Los Angeles", "Nashville"],
        "New York": ["Los Angeles", "D.C", "Chicago"],
        "Miami": ["Los Angeles", "Nashville"],
        "D.C": ["New York", "Chicago"],
        "Nashville": ["Houston", "Miami"],
        "Chicago": ["New York", "D.C"]
    }

    # 4. Clearly display the graph structure.
    for departure, arrival in flightPlan.items():
        print("...Planes departing from", departure, f"will arrive in {' or '.join(arrival)}")
    print("...Flight Plan:", flightPlan)

    # 5. Use comments to explain what the nodes and edges represent.
    # The nodes represent the items in a graph. In this case, they represent each city
    # The edges represent the connections between 2 nodes


    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")

    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    print("...Performing a Breadth-First Search traversal with Los Angeles as the starting node")
    print(f"...Result: {' -> '.join(bfs(flightPlan, "Los Angeles"))}")

    # 5. Add at least one additional node or edge...
    print("...Adding flights between Nashville and Memphis")
    flightPlan["Memphis"] = ["Nashville"]
    flightPlan["Nashville"] = ["Houston", "Miami", "Memphis"]
    print("...Flight Plan:", flightPlan)

    #    ...and demonstrate the updated traversal.
    print("...Performing a Breadth-First Search traversal with Los Angeles as the starting node")
    print(f"...Result: {' -> '.join(bfs(flightPlan, "Los Angeles"))}")

    # BFS visits nodes level-by-level by storing and visiting discovered nodes in order


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # - Empty graph
    print("...Creating an empty friends List")
    friendsList = {}
    print("...Friends List:", friendsList)

    # - Handle a missing start node safely
    # Result: Graph is empty so the dictionary and the traversal results queue is empty
    print("...Performing a Breadth-First Search traversal with Sam as the starting node")
    print(f"...Result: {' -> '.join(bfs(friendsList, "Sam"))}")

    # - Graph containing only one node
    # Result: Only 1 item is listed in the dictionary, and it returns in BFS queue
    print("...The Sam has added Alex as a friend")
    friendsList["Sam"] = ["Alex"]
    print("...Friends List:", friendsList)
    print("...Performing a Breadth-First Search traversal with Sam as the starting node")
    print(f"...Result: {' -> '.join(bfs(friendsList, "Sam"))}")

if __name__ == "__main__":
    main()