# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
I created a graph that depicted a flight plan. 
2. Perform BFS traversal.
I performed BFS traversal on a populated and empty graph.
3. Add nodes or edges.
I added multiple nodes and edges.
4. Demonstrate edge cases.
I demonstrated the edge cases for an empty graph, a missing start node, and a graph containing only 1 node. 
5. Analyze BFS behavior.
I analyzed BFS behavior in my comments and compared it to depth-first search.
6. Create a real-world graph example.
I created 2 real-world graph examples. I demonstrated a flight plan that stores the connecting flights between cities, as well as a friends list that stores the friends added on social media. 


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
   This project allowed me to build upon my skills in Data Structures Implementation, Programming Fundamentals, Algorithmic Thinking, Technical Evaluation and Tradeoff Analysis. By building these skills, I am able to work towards the end-of-program skill of Algorithms and Data Structures.
2. What challenges did you encounter, and how did you overcome them?
   My biggest challenge this week was translating the Zybook notes from Java to Python. This usually takes me a while. The biggest hiccup this week is that I kept getting a NoneType Error for “for edge in graph.get(currentVertex)” because I was trying to mirror “for(Edge edge : getEdgesFrom(currentVertex)). Eventually, I learned that I had to use “for edge in graph.get(currentVertex, [])” instead. That way if there isn’t anything to get it returns an empty list.
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.
   BFS starts at the given vertex and then visits the other vertices level-by-level (aka distance 1, then 2, etc). Depth-first starts at the given vertex and then completely goes down each adjacent path to visit each vertex. To put it plainly, BFS is FIFO and DFS is LIFO. BFS is used in situations where you prioritize close connections. For example, recommending friends based on a mutual friend, or trying to find the shortest flight possible. DFS is used when you prioritize distant connections. For example, crawling web pages by following links or following a chain of similar genres to discover niche content. 

