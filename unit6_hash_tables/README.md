# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
I created an empty dictionary and then populated it. 

2. Demonstrate lookup operations.
I demonstrated look up operations by using .get and key in dict.

3. Demonstrate update operations.
I demonstrated update operations by reassigning the value for the target key.

4. Demonstrate delete operations.
I demonstrated delete operation by using .pop, but I also explained how to use del

5. Test edge cases.
I tested the edge cases for Looking up, Deleting, and Updating a missing key as well as using an empty dictionary

6. Create a real-world scenario.
My real world scenario for this project was a dictionary that stores login information 

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
This project allowed me to build upon my skills in Data Structures Implementation, Programming Fundamentals, Algorithmic Thinking, Technical Evaluation and Tradeoff Analysis. 
By building these skills, I am able to work towards the end-of-program skill of Algorithms and Data Structures.

2. What challenges did you encounter, and how did you overcome them?
For this week’s project, I struggled – though not significantly – on deciding what to write. 
I wasn’t sure if I was structuring the code as the professor expected. Should I have used an if-else clause of was .get enough? 
Did it matter if I used .pop or del? Should I have been more detailed in my explanations or am I just beating a dead horse? 
Since this project only had a main method, instead of multiple operation methods, I decided to just call the built in python methods. 
If there were multiple ways to complete a todo requirement, I explained all of them and either called just one method or called both in the same line. 
And finally, when it came to the explanations, I based them on the various chapters in the zbooks textbook.

3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.
According to chapters 3.1 and 8.3 of the zybooks textbook, “A hash table is a data structure that stores unordered items by mapping (or hashing) each item to a location in an array…
A hash table collision occurs when two different keys map to the same bucket index.” When working with hash tables, you are able to insert, search, and remove keys in worst case O(1) time.