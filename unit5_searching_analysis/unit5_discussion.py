"""
=====================================================
UNIT 5 DISCUSSION: SEARCH ALGORITHMS (LINEAR vs BINARY)
=====================================================

INSTRUCTIONS:
In this assignment, you will implement and analyze two
fundamental search algorithms: linear search and binary search.

You will demonstrate your understanding by modifying the
provided code, running experiments on different dataset sizes,
and clearly explaining your results through code comments
and program output.
"""


def linear_search(lst, target):
    """
    TODO (Student):
    Implement a linear search algorithm.

    Requirements:
    - Search the list from beginning to end.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining why linear search
      has O(n) time complexity.
    """
    # - Add comments explaining why linear search has O(n) time complexity.
    # Linear search goes index by index

    elemCount = 0
    # - Search the list from beginning to end.
    for i in range(len(lst)):
        elemCount += 1
        if lst[i] == target:
            # - Return the index if the target is found.
            print("...Found", target, "after comparing", elemCount, "elements." )
            return i
    print("...Did not find", target, "after comparing", elemCount, "elements." )
    # - Return -1 if the target is not found.
    return -1


def binary_search(lst, target):
    """
    TODO (Student):
    Implement a binary search algorithm.

    Requirements:
    - Assume the list is already sorted.
    - Repeatedly reduce the search space by half.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining how each iteration
      reduces the search space.
    """
    # - Add comments explaining how each iteration reduces the search space.
    # If the target is greater than middle element, then reduce search space to between middle and highest element
    # If the target is less than middle element, then reduce search space to between lowest and middle element

    elemCount = 0
    low = 0
    high = len(lst)-1
    # - Assume the list is already sorted.
    while high >= low:
        elemCount += 1
        # - Repeatedly reduce the search space by half.
        mid = (high + low) // 2
        if lst[mid] < target:
            # If the target is greater than middle element, then reduce search space to between middle and highest element
            low = mid + 1
        elif lst[mid] > target:
            # If the target is less than middle element, then reduce search space to between lowest and middle element
            high = mid - 1
        else:
            # - Return the index if the target is found.
            print("...Found", target, "after comparing", elemCount, "elements." )
            return mid
    # - Return -1 if the target is not found.
    print("...Did not find", target, "after comparing", elemCount, "elements." )
    return -1


def main():
    # Variables for project
    fullDataSet = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
    smallEndpoint = 5
    largeEndpoint = 25
    index = 0

    print("=== UNIT 5: SEARCH ALGORITHMS ===")

    # ===============================
    # TODO (Student): SMALL DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a small sorted dataset.
    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that exists
    #    - a value that does not exist
    # 4. Use comments to clearly explain the results.

    print("\n=== SMALL DATASET TEST ===")
    print("TODO: Create a small dataset and test both searches.")

    # 1 Create a small sorted dataset.
    print("...Creating a small sorted dataset.")
    projDataSet = []
    # Populates empty list from an initial list -- up until a certain point
    while index < smallEndpoint:
        projDataSet.append(fullDataSet[index])
        print("...Added", fullDataSet[index], "to dataset.")
        index += 1
    print("...Dataset: ", projDataSet)

    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that exists
    print("\n...Searching for value that exists")
    print("...Searching for 4 in dataset")
    print("...Linear Search:")
    print("...Value 4 is located at index:", linear_search(projDataSet, 4))
    print("...Binary Search:")
    print("...Value 4 is located at index:", binary_search(projDataSet, 4))

    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that does not exist
    print("\n...Searching for a value that DOES NOT exist")
    print("...Searching for 20 in dataset")
    print("...Linear Search:")
    print("...Value 20 is located at index:", linear_search(projDataSet, 20))
    print("...Binary Search:")
    print("...Value 20 is located at index:", binary_search(projDataSet, 20))


    # ===============================
    # TODO (Student): LARGE DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a much larger sorted dataset.
    # 2. Test both search algorithms.
    # 3. Compare the results.
    # 4. Use comments to explain why binary search becomes more
    #    efficient as datasets grow larger.

    print("\n=== LARGE DATASET TEST ===")
    print("TODO: Create a larger dataset and compare results.")

    # 1. Create a much larger sorted dataset.
    print("...Expanding dataset")
    # Expands list by appending the rest of the initial list
    while index < largeEndpoint:
        projDataSet.append(fullDataSet[index])
        print("...Added", fullDataSet[index], "to dataset.")
        index += 1
    print("...Dataset: ", projDataSet)

    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that exists
    print("\n...Searching for value that exists")
    print("...Searching for 15 in dataset")
    print("...Linear Search:")
    print("...Value 15 is located at index:", linear_search(projDataSet, 15))
    print("...Binary Search:")
    print("...Value 15 is located at index:", binary_search(projDataSet, 15))

    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that does not exist
    print("\n...Searching for a value that DOES NOT exist")
    print("...Searching for 30 in dataset")
    print("...Linear Search:")
    print("...Value 30 is located at index:", linear_search(projDataSet, 30))
    print("...Binary Search:")
    print("...Value 30 is located at index:", binary_search(projDataSet, 30))

    # 4. Use comments to explain why binary search becomes more efficient as datasets grow larger.
    # Binary search does not go index by index.
    # In fact, by repeatedly comparing the target to the middle element and reducing the search space
    # ...you are able to iterate through significantly lesser indexes as the database grows


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Single-element list
    # - Value not present
    # - Value at the first position
    # - Value at the last position
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    print("...Creating a new empty dataset")
    edgeCase = []

    # - Empty list
    # Result: Search returns nothing
    print("\n...Searching an empty list")
    print("...Searching for 5 in dataset")
    print("...Linear Search:")
    print("...Value 5 is located at index:", linear_search(edgeCase, 5))
    print("...Binary Search:")
    print("...Value 5 is located at index:", binary_search(edgeCase, 5))

    print("\n...Adding only value 5 to dataset")
    edgeCase.append(5)

    # - Single-element list
    # Result: One one element to be found in the list
    print("\n...Searching a single-element list")
    print("...Searching for 5 in dataset")
    print("...Linear Search:")
    print("...Value 5 is located at index:", linear_search(edgeCase, 5))
    print("...Binary Search:")
    print("...Value 5 is located at index:", binary_search(edgeCase, 5))

    print("\n...Adding value 10 to dataset")
    edgeCase.append(10)
    print("...Adding value 15 to dataset")
    edgeCase.append(15)

    # - Value not present
    # Result: Search returns nothing
    print("\n...Searching for a value not in the dataset")
    print("...Searching for 7 in dataset")
    print("...Linear Search:")
    print("...Value 7 is located at index:", linear_search(edgeCase, 7))
    print("...Binary Search:")
    print("...Value 7 is located at index:", binary_search(edgeCase, 7))

    # - Value at the first position
    # Result: Linear Search is faster than Binary Search
    print("\n...Searching when the target value is at the first position")
    print("...Searching for 5 in dataset")
    print("...Linear Search:")
    print("...Value 5 is located at index:", linear_search(edgeCase, 5))
    print("...Binary Search:")
    print("...Value 5 is located at index:", binary_search(edgeCase, 5))

    # - Value at the last position
    # Result: Binary Search is faster than Linear Search
    print("\n...Searching when the target value is at the last position")
    print("...Searching for 15 in dataset")
    print("...Linear Search:")
    print("...Value 15 is located at index:", linear_search(edgeCase, 15))
    print("...Binary Search:")
    print("...Value 15 is located at index:", binary_search(edgeCase, 15))


    # ===============================
    # (Student): REAL-WORLD SCENARIO
    # ===============================
    #
    # 5. Create a real-world search scenario.
    #
    print("\n=== REAL-WORLD SEARCH SCENARIO ===")
    print("TODO: Create a real-world search scenario.")
    print("Scenario: You might use different search methods to search for a contact's name.")
    groupChat = ["Katie", "Abdul", "Sam", "Grace", "Craig"]
    contactList = ["Abdul", "Craig", "Grace", "Katie", "Sam"]

    print("\n...If you are searching the unsorted members list of a group chat, you might prefer a Linear Search.")
    print("Spoiler: A Binary Search returns unfound despite being in the list since the method was coded for a sorted list")
    print("...Group Chat:", groupChat)
    print("...Searching for Abdul")
    print("...Linear Search:")
    print("...Abdul is located at index:", linear_search(groupChat, "Abdul"))
    print("...Binary Search:")
    print("...Abdul is located at index:", binary_search(groupChat, "Abdul"))

    print("\n...If you are searching a sorted contacts list, you might prefer a Binary Search.")
    print("...Contacts List:", contactList)
    print("...Searching for Katie")
    print("...Linear Search:")
    print("...Katie is located at index:", linear_search(contactList, "Katie"))
    print("...Binary Search:")
    print("...Katie is located at index:", binary_search(contactList, "Katie"))


if __name__ == "__main__":
    main()