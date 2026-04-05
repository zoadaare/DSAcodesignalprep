from heapq import heappush, heappop, heapify, heappushpop
from queue import PriorityQueue
from unittest import result


def build_min_heap_from_list(arr):
    """Build min heap from an array using heapify"""
    if not arr:
        return []
    heap = arr.copy()
    heapify(heap)
    return heap

def build_min_heap_push(arr):
    """Build min heap by pushing elements one by one"""
    heap = []
    _ = [heappush(heap, num) for num in arr]
    return heap

def find_k_largest(arr, k):
    """Find k largest elements using min heap"""
    if k <= 0 or not arr:
        return []
    if k >= len(arr):
        return sorted(arr, reverse=True)
    
    # Min heap to keep track of k largest
    min_heap = arr[:k]
    heapify(min_heap)
    _ = [heappushpop(min_heap, num) if len(min_heap) > 0 and num > min_heap[0] else None for num in arr[k:]]
    
    return sorted(min_heap, reverse=True)

def priority_queue_example():
    """Example of using PriorityQueue for max heap (since PriorityQueue is min heap by default)"""
    pq = PriorityQueue()
    # To simulate max heap, use negative values
    elements = [3, 1, 4, 1, 5]
    _ = [pq.put(-elem) for elem in elements] # Negative for max heap
    
    result = []
    while not pq.empty():
        result.append(-pq.get())
    return result  # [5, 4, 3, 1, 1]

def find_k_largest_priority(arr, k):
    """Find k largest elements using PriorityQueue (thread-safe min-heap)"""
    if k <= 0 or not arr:
        return []
    if k >= len(arr):
        return sorted(arr, reverse=True)

    # Use PriorityQueue as a min-heap (without negation, keep min-heap semantics)
    # We maintain a min-heap of size k for the k largest elements
    # The root is the smallest of the k largest (first to be replaced)
    pq = PriorityQueue()
    
    # Add first k elements to the priority queue
    for x in arr[:k]:
        pq.put(x)
    
    # For remaining elements, if larger than the smallest in heap, replace it
    for e in arr[k:]:
        # Peek at the smallest in the min-heap
        smallest = pq.queue[0]  # Access internal queue to peek
        if e > smallest:
            pq.get()  # Remove the smallest
            pq.put(e)  # Add the new larger element
    
    # Extract all elements and sort in descending order
    result = []
    while not pq.empty():
        result.append(pq.get())
    
    return sorted(result, reverse=True)


