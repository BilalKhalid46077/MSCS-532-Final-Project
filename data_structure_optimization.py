# Bilal Khalid
# Optimization Technique and Implementation Project Report
# MSCS-532-B01: Algorithms & Data Structures

import time
import random


# PART 1: Build my own simple linked list
# A linked list is just a bunch of little "Node" boxes. Each box holds
# one number and a pointer (a reference) to the next box. Because each
# Node is created separately with its own call to the memory allocator,
# Python (like C++) does NOT guarantee they end up next to each other
# in memory. That is exactly the "poor spatial locality" problem the
# paper talks about.

class Node:
    # Each node just stores a value and a link to the next node
    def __init__(self, value):
        self.value = value
        self.next = None


class MyLinkedList:
    # A very basic linked list with just an append and a way to walk
    # through all the values (traverse)
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, value):
        # Make a brand new node and stick it at the end of the list
        new_node = Node(value)
        if self.head is None:
            # list was empty, so this new node becomes the first one
            self.head = new_node
            self.tail = new_node
        else:
            # hook the new node onto the end and move the tail pointer
            self.tail.next = new_node
            self.tail = new_node

    def sum_all(self):
        # Walk from node to node
        # and add up every value we find along the way
        total = 0
        current = self.head
        while current is not None:
            total += current.value
            current = current.next
        return total


# PART 2: The "array style" version using a normal Python list
# Python's built-in list stores references in one continuous block of
# memory, similar in spirit to C++'s std::vector. 

def build_array(values):
    # Just dump everything into a plain Python list
    return list(values)


def sum_array(values):
    # Add everything up by walking through the array in order
    total = 0
    for v in values:
        total += v
    return total


# PART 3: Helper to time how long a function takes to run
def time_it(func, *args, repeats=5):
    best_time = None
    for _ in range(repeats):
        start = time.perf_counter()
        func(*args)
        elapsed = time.perf_counter() - start
        if best_time is None or elapsed < best_time:
            best_time = elapsed
    return best_time


# PART 4: Main experiment
def run_experiment(n):
    print(f"\n--- Testing with {n:,} elements ---")

    # make some random numbers to work with, same numbers for both
    # structures so the comparison is fair
    random.seed(42)
    values = [random.randint(1, 1000) for _ in range(n)]

    # build the linked list version
    linked_list = MyLinkedList()
    for v in values:
        linked_list.append(v)

    # build the array version
    array_version = build_array(values)

    # time how long it takes to sum everything up in each structure
    linked_list_time = time_it(linked_list.sum_all)
    array_time = time_it(sum_array, array_version)

    print(f"Linked list sum time: {linked_list_time:.6f} seconds")
    print(f"Array (list) sum time: {array_time:.6f} seconds")

    if array_time > 0:
        speedup = linked_list_time / array_time
        print(f"Array version was about {speedup:.2f}x faster")

    return linked_list_time, array_time


if __name__ == "__main__":
    print("Data Structure Optimization Demo")
    print("Comparing a hand-built linked list vs. Python's built-in list")
    print("(this models the linked-list -> vector fix described in the")
    print(" HPC performance bug paper by Azad et al., 2023)")

    # I test a few different sizes to see if the gap grows as the
    # data gets bigger, which is what I would expect from a cache
    # locality problem
    sizes_to_test = [10_000, 100_000, 500_000]

    results = []
    for size in sizes_to_test:
        ll_time, arr_time = run_experiment(size)
        results.append((size, ll_time, arr_time))

    # print a little summary table at the end
    print("\n--- Summary ---")
    print(f"{'Size':>10} | {'Linked List (s)':>16} | {'Array (s)':>10} | {'Speedup':>8}")
    for size, ll_time, arr_time in results:
        speedup = ll_time / arr_time if arr_time > 0 else 0
        print(f"{size:>10,} | {ll_time:>16.6f} | {arr_time:>10.6f} | {speedup:>7.2f}x")