# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
I tested both Bubble Sort and Merge Sort on multiple different datasets.
2. Use multiple datasets.
I used multiple datasets with different values. 
3. Demonstrate edge cases.
I demonstrated edge cases for an empty list, a list with duplicate values, and a single-element list.
4. Analyze performance.
In my reflection essay and comments, I analyzed the performance of both bubble sort and merge sort. 
5. Create a real-world sorting example.
I created a real-world sorting example where you had to alphabetically sort a really large song library. 

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
   This assignment allowed me to build on my Algorithms and Data Structures skills by further developing my skills in Data Structures Implementation, Programming Fundamentals, Algorithmic Thinking, Technical Evaluation and Tradeoff Analysis.

2. What challenges did you encounter, and how did you overcome them?
   My greatest challenge was trying to code the merge_sort method. The zbooks section was coded in Java and had multiple parameters while this assignment is coded in python and the only parameters are the lists. As such, it took a bit of trial and error to translate everything as I’m still a bit rusty going between languages. I also forgot to create a way to leave the recursive call initially, so I kept getting a recursion error. But after repeatedly comparing my code to the example, I eventually caught it.

3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.
   Bubble sort is considered impractical for real world use due to its runtime of O(N^2). Merge Sort is considered efficient for large datasets and scalable systems due to its runtime of O(n log n). Merge sort is also suitable for datasets where you have to  preserve the relative order of equal elements.