import time
import random

# Function A
def get_first(data):
    return data[0]

"""O(1) - We constantly have the same time complexity becuase we repeatedly do only on operation."""


# Function B
def count_matches(data, target):
    count = 0
    for item in data:
        if item == target:
            count += 1
    return count

"""O(n) - The function cycles through the entire loop to find matches by visiting each element once. The time complexity is linear."""
"""More data = more operations in an equal amount"""


# Function C
def all_pairs(data):
    pairs = []
    for i in range(len(data)):
        for j in range(len(data)):
            pairs.append((data[i], data[j]))
    return pairs

"""O(n²) We have a loop with a nested loop. We loop through elements twice. Quadratic time."""


# Function D
def mystery(n):
    count = 0
    while n > 1:
        n = n // 2
        count += 1
    return count

"""n is reduced by half each iteration. This is logarithmic time."""



# Function E
def process(data):
    total = sum(data)           # Line 1
    sorted_data = sorted(data)  # Line 2
    first = data[0]             # Line 3
    return total, sorted_data, first

"""O(n log n) The sorted data"""


# Write two different functions that both count how many pairs of numbers in a list sum to a given target. One should be O(n²) (nested loops), the other should be O(n) (using a set or dictionary). Benchmark both on lists of size 1,000, 5,000, and 10,000 using the timing pattern from the Guided Example.


"""O(n²) (nested loops)"""

def pair_nest(data):
    count = 0
    for num in range(len(data)):
        for num2 in range(num+1, len(data)):
            if data[num] == data[num2]:
                count += 1
                return count 
    return False

"""O(n) - using a set or dictionary"""

def pair_set(data):
    match = []
    for num in data:
        if num in match:
            return True
        match.append(num)
    return False


def benchmark(func, data):
    """How much time a function needs to complete all steps"""
    start = time.time()
    func(data)
    end = time.time()
    return end - start


"""Timing Pattern:"""
sizes = [1000, 5000, 10000, 20000]

for size in sizes:
    data = list(range(size))
    random.shuffle(data)
    
    t1 = benchmark(pair_nest, data)
    t2 = benchmark(pair_set, data)

    print(f"n={size:>6} |  Pair Nested:{t1:.10f}s  |  Pair Set:{t2:12.4f}s")

