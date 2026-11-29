"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # - Create a copy of the original list.
    sortedList = lst.copy()
    for i in range(len(sortedList) - 1):
        for j in range(len(sortedList) - i - 1):
            # - Compare adjacent elements.
            if sortedList[j] > sortedList[j+1]:
                # - Swap elements when they are out of order.
                temp = sortedList[j]
                sortedList[j] = sortedList[j+1]
                sortedList[j+1] = temp
                # - Continue until the list is sorted.
    # - Return the sorted list.
    return sortedList


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Ends the recursive loop when the list is just 1 element or empty
    if len(lst) <= 1:
        return lst

    # Find the midpoint
    mid = len(lst) // 2

    # - Divide the list into smaller halves.
    leftHalf = lst[:mid]
    rightHalf = lst[mid:]

    # - Sort each half recursively.
    sortedLeftHalf = merge_sort(leftHalf)
    sortedRightHalf = merge_sort(rightHalf)

    # - Merge the sorted halves together.
    # - Return the sorted list.
    return merge(sortedLeftHalf, sortedRightHalf)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    # - Build a new sorted result list.
    mergedList = []
    # Index holder
    leftPos = 0
    rightPos = 0

    while leftPos < len(left) and rightPos < len(right):
        # - Compare values from the left and right lists.
        if left[leftPos] <= right[rightPos]:
            mergedList.append(left[leftPos])
            leftPos += 1
        else:
            mergedList.append(right[rightPos])
            rightPos += 1

    # - Append any remaining values.
    while leftPos < len(left):
        mergedList.append(left[leftPos])
        leftPos += 1
    while rightPos < len(right):
        mergedList.append(right[rightPos])
        rightPos += 1

    # - Return the merged sorted list.
    return mergedList


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    # 1. Create an unsorted list containing at least 7 values.
    print("...Creating an unsorted list")
    firstDataset = [63, 2, 76, 31, 3, 5, 18]

    # 2. Display the original list.
    print("...List:", firstDataset)

    # 3. Sort the list using Bubble Sort.
    bubbleSortedList = bubble_sort(firstDataset)

    # 4. Sort the same list using Merge Sort.
    mergeSortedList = merge_sort(firstDataset)

    # 5. Clearly label and display all results.
    print("...Bubble Sorted List:", bubbleSortedList)
    print("...Merge Sorted List:", mergeSortedList)


    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    print("...Creating an unsorted list")
    secondDataset = [74, 22, 32, 4, 16, 44, 9]

    # Display the original list.
    print("...List:", secondDataset)

    # 3. Sort using both algorithms.
    # Sort the list using Bubble Sort.
    bubbleSortedList = bubble_sort(secondDataset)
    # Sort the same list using Merge Sort.
    mergeSortedList = merge_sort(secondDataset)

    # 4. Compare the results.
    # Clearly label and display all results.
    print("...Bubble Sorted List:", bubbleSortedList)
    print("...Merge Sorted List:", mergeSortedList)


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # - Empty list
    print("...Creating an empty list")
    edgeCaseList = []
    bubbleSortedList = bubble_sort(edgeCaseList)
    mergeSortedList = merge_sort(edgeCaseList)
    print("...List:", edgeCaseList)
    print("...Bubble Sorted List:", bubbleSortedList)
    print("...Merge Sorted List:", mergeSortedList)

    # - Single-element list
    print("\n...Adding 5 to list")
    edgeCaseList.append(5)
    bubbleSortedList = bubble_sort(edgeCaseList)
    mergeSortedList = merge_sort(edgeCaseList)
    print("...List:", edgeCaseList)
    print("...Bubble Sorted List:", bubbleSortedList)
    print("...Merge Sorted List:", mergeSortedList)

    # - List with duplicate values
    print("\n...Adding 5 to list again")
    edgeCaseList.append(5)
    bubbleSortedList = bubble_sort(edgeCaseList)
    mergeSortedList = merge_sort(edgeCaseList)
    print("...List:", edgeCaseList)
    print("...Bubble Sorted List:", bubbleSortedList)
    print("...Merge Sorted List:", mergeSortedList)


    # ===============================
    # (Student): REAL WORLD SCENARIO
    # ===============================
    #
    print("\n=== REAL WORLD SCENARIO ===")
    print("TODO: Create a real-world sorting example.")

    # zbooks chapter 9.2 "Because of the nested loops, bubble sort has a runtime of O(N^2)
    # Bubble sort is often considered impractical for real-world use because many faster sorting algorithms exist."

    print("Scenario: Alphabetically sorting a music library with over 3,000 songs")
    # "How Would You Sort This" from Unit 7 learning resources in the classroom
    # "Merge Sort performs efficiently on large datasets with guaranteed O(n log n) performance, making it suitable for scalable systems."
    # "Merge Sort is stable, meaning it preserves the relative order of equal elements."

    realWorld = ["Alice", "Somewhere Only We Know", "Somewhere Over the Rainbow", "Break Free", "Sweet Caroline", "Iris", "Home"]

    print("...Unsorted Song List:", realWorld)
    print("...Merge Sorted Song List:", merge_sort(realWorld))


if __name__ == "__main__":
    main()