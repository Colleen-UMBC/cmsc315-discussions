# Unit 5 Discussion: Search Algorithms

## Overview

This assignment compares linear search and binary search.

## Learning Objectives

- Implement linear search
- Implement binary search
- Compare performance
- Analyze algorithm efficiency

## Requirements

1. Test both algorithms on a small dataset.
I tested both algorithms on a list with only 5 elements.
2. Test both algorithms on a large dataset.
I tested both algorithms on a list with 25 elements.
3. Demonstrate edge cases.
I demonstrated the edge case results for Empty list, Single-element list, Value not present, Value at the first position, and Value at the last position.
4. Analyze performance.
Linear search works better for databases that are smaller, unsorted, or have the target value at the front.
Binary search works better for databases that are larger, sorted, or have the target value at the back.
5. Create a real-world search scenario.
I compared using linear and binary search to find a contact in an unsorted group chat and a sorted contact list. 


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
This assignment allowed me to build upon my skills in Algorithms and Data Structures. 
This in turn allows me to build on my skills in Data Structures Implementation, Programming Fundamentals, Algorithmic Thinking, Technical Evaluation and Tradeoff Analysis.
2. What challenges did you encounter, and how did you overcome them?
I struggled with my usual challenge, ie. translating the zybooks Java lessons into the python project. 
My solution was to just code in a mixture of the two languages, immediately go back over the code and rewrite it to work in python, and then run the code to see if I missed anything. 
My second issue was that I initially coded “for i in lst: if lst[i] == target” in the linear_search method and I kept receiving an out of bounds error. 
I intended to use it like “for (int i = 0; i < numbers.length; i++) {if (numbers[i] == key)} “ but realized that wouldn’t work since the former was looping through the values and not the indexes. 
That means that for a list [10, 50, 100], I was basically saying lst[100] instead of lst[2]. So I changed it to “for i in range(len(lst))”
3. Explain when to use linear versus binary search, including tradeoffs in real-world scenarios.
Linear search works better for databases that are smaller, unsorted, or have the target value at the front.
Binary search works better for databases that are larger, sorted, or have the target value at the back.
I demonstrated this by comparing the results of when I used a linear and a binary search to find a contact in an unsorted group chat and in a sorted contact list. 