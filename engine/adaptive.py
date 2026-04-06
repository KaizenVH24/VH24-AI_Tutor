def generate_explanation(topic, level, performance=None):

    if performance is not None:
        if performance < 50:
            level = "Beginner"
        elif performance > 80:
            level = "Advanced"

    topic = topic.lower()

    if "binary search" in topic:
        return binary_search(level)
    elif "linear search" in topic:
        return linear_search(level)
    elif "stack" in topic:
        return stack(level)
    elif "queue" in topic:
        return queue(level)
    elif "linked list" in topic:
        return linked_list(level)
    elif "recursion" in topic:
        return recursion(level)
    elif "array" in topic:
        return array(level)
    elif "sorting" in topic:
        return sorting(level)
    elif "hashing" in topic:
        return hashing(level)
    else:
        return "Topic not available yet."


def linear_search(level):
    return """
Linear Search is the simplest searching technique used to find an element in a list.

It works by checking each element one by one from the beginning until the target is found.
If the element matches, the search stops and returns the position.

If the element is not found, the search continues until the end of the list.

This method does not require the data to be sorted.

Although it is simple to implement, it is not efficient for large datasets.

Time Complexity: O(n)

Linear search is useful when the dataset is small or unsorted.

It is often used as a baseline for comparing other algorithms.
"""


def stack(level):
    return """
A Stack is a linear data structure that follows the LIFO principle (Last In First Out).

This means the last element added is the first one to be removed.

Common operations include push (add), pop (remove), and peek (view top element).

Stacks are widely used in function calls, recursion, and expression evaluation.

For example, undo operations in applications use stacks.

Stacks can be implemented using arrays or linked lists.

They are simple but powerful structures in problem solving.

Time complexity for operations is generally O(1).
"""


def queue(level):
    return """
A Queue is a linear data structure that follows FIFO (First In First Out).

The first element added is the first one to be removed.

Basic operations include enqueue (insert) and dequeue (remove).

Queues are used in scheduling tasks, handling requests, and buffering data.

Examples include printer queues and CPU scheduling.

Queues can be implemented using arrays or linked lists.

Variants include circular queue and priority queue.

Operations usually take O(1) time.
"""


def linked_list(level):
    return """
A Linked List is a data structure made of nodes connected using pointers.

Each node contains data and a reference to the next node.

Unlike arrays, linked lists do not store elements in contiguous memory.

This makes insertion and deletion efficient.

However, accessing elements is slower compared to arrays.

Types include singly, doubly, and circular linked lists.

Linked lists are useful when frequent insertions and deletions are required.

Traversal time complexity is O(n).
"""


def recursion(level):
    return """
Recursion is a technique where a function calls itself to solve a problem.

It breaks the problem into smaller subproblems of the same type.

Each recursive function must have a base case to stop infinite calls.

A common example is calculating factorial or Fibonacci numbers.

Recursion makes code simpler but can increase memory usage.

Each recursive call is stored in the call stack.

If not handled properly, it can cause stack overflow.

Time complexity depends on the number of recursive calls.
"""


def array(level):
    return """
An Array is a collection of elements stored in contiguous memory locations.

Each element can be accessed using its index.

Arrays allow fast access to elements with O(1) time complexity.

However, insertion and deletion can be costly.

Arrays are widely used due to their simplicity and efficiency.

They are the base for many other data structures.

Arrays can be static or dynamic.

Examples include lists in Python.
"""


def sorting(level):
    return """
Sorting is the process of arranging elements in a specific order.

The order can be ascending or descending.

Common sorting algorithms include bubble sort, selection sort, and merge sort.

Sorting improves efficiency in searching and data processing.

Different algorithms have different time complexities.

For example, bubble sort is O(n^2), while merge sort is O(n log n).

Sorting is widely used in databases and real-world applications.

Choosing the right algorithm depends on the use case.
"""


def hashing(level):
    return """
Hashing is a technique used to map data to fixed-size values using a hash function.

It allows fast data retrieval.

Hash tables use hashing to store key-value pairs.

The main advantage is constant time complexity for search operations.

Collisions can occur when two keys map to the same value.

Techniques like chaining and open addressing handle collisions.

Hashing is used in databases, caching, and indexing.

Average time complexity is O(1).
"""

def binary_search(level):

    if level == "Beginner":
        return """
Binary Search is a method used to find an element in a sorted list efficiently.

Instead of checking every element one by one, it starts from the middle of the list.
If the middle element is the target, the search stops immediately.

If the target is smaller than the middle element, the search continues on the left half.
If the target is larger, the search continues on the right half.

This process keeps dividing the list into halves until the element is found or the list becomes empty.

Binary Search only works on sorted data.
This makes it much faster than linear search.

For example, in a list of 1000 elements, Binary Search can find the element in around 10 steps.

This efficiency comes from reducing the problem size at every step.
"""

    elif level == "Intermediate":
        return """
Binary Search is an efficient searching algorithm that works on sorted arrays.

The main idea is to divide the search space into halves repeatedly.
We start by calculating the middle index of the array.

If the middle element matches the target, we return the index.
If the target is smaller, we move to the left half.
If the target is greater, we move to the right half.

This process continues until the element is found or the search space is exhausted.

Binary Search has a time complexity of O(log n), which makes it very efficient for large datasets.

However, it requires the data to be sorted beforehand.

This algorithm is commonly used in databases, search engines, and optimized systems.
"""

    else:
        return """
Binary Search is a classic divide-and-conquer algorithm used on sorted datasets.

It works by repeatedly halving the search interval.
At each step, the middle element is compared with the target value.

If equal, the index is returned.
If the target is smaller, the search continues in the left subarray.
If larger, the search continues in the right subarray.

The algorithm terminates when the search interval becomes empty.

Time Complexity: O(log n)
Space Complexity: O(1) for iterative version

Binary Search is highly efficient and is often used in performance-critical systems.

It is also the base concept for more advanced algorithms like binary search trees and optimization problems.
"""