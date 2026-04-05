from collections import defaultdict, Counter
import string
from heapq import heappush, heappop
from queue import PriorityQueue
import heapq

class solution:
    def __init__(self):
        pass
    
    def has_dups(self, arr: list) -> bool:
        # Check for duplicates using a set (efficient O(n) time, O(n) space)
        # Algorithm: iterate through array, track seen elements in set
        # Returns True if any duplicate found, False otherwise
       lv_seen = set()

       for e in (arr):
           if e in lv_seen:
               return True
           lv_seen.add(e)
       return False

    def isAnagram(self, s: str, t: str) -> bool:
        lv_dflt_bskt = defaultdict(int, {x: 0 for x in string.ascii_lowercase})

        lv_s_key = ''.join(str(lv_dflt_bskt[ch] + s.lower().count(ch)) for ch in lv_dflt_bskt)
        lv_t_key = ''.join(str(lv_dflt_bskt[ch] + t.lower().count(ch)) for ch in lv_dflt_bskt)

        return lv_s_key == lv_t_key

    def isAnagram2(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        lv_dflt_bskt = defaultdict(int,{ch: 0 for ch in string.ascii_lowercase})

        for i,c in enumerate(s):
            lv_dflt_bskt[c] += s.lower().count(c)
            lv_dflt_bskt[t[i]] -= t.lower().count(t[i])
            print(lv_dflt_bskt.values())
        return all( x == 0 for x in lv_dflt_bskt.values())

    def find_nums_sum2trgt(self, nums: list, target: int) -> list:
        lv_seen = {}
        for e in (nums):
            complement = target - e
            if complement in lv_seen:
                return [lv_seen[complement], nums.index(e)]
            lv_seen[e] = nums.index(e)

        return []  # Return empty list if no pair found

    def find_k_elements(self, nums: list, target: int) -> list:
        pq=PriorityQueue()
        [pq.put((-count, num)) for num, count in Counter(nums).items()]
        return [pq.get()[1] for _ in range(min(target, pq.qsize()))]
    
    def build_min_heap(self, nums: list) -> list:
        """
        Convert a list into a min heap using heapq.heapify().
        Returns a list where the heap property is satisfied:
        parent at index i has children at 2*i+1 and 2*i+2
        and parent <= children (min heap).
        
        Time Complexity: O(n)
        Space Complexity: O(1) - heapifies in-place, but returns a new list
        
        Args:
            nums: List of comparable elements
            
        Returns:
            A list representing a min heap
        """
        if not nums:
            return []
        
        # Create a copy to avoid modifying the original list
        heap = nums.copy()
        heapq.heapify(heap)
        return heap
    
    def build_min_heap_manual(self, nums: list) -> list:
        """
        Manually build a min heap by pushing elements one by one.
        This demonstrates the heappush operation.
        
        Time Complexity: O(n log n)
        Space Complexity: O(n)
        
        Args:
            nums: List of comparable elements
            
        Returns:
            A list representing a min heap
        """
        heap = []
        for num in nums:
            heapq.heappush(heap, num)
        return heap
    
    def get_min_heap_operations(self, nums: list) -> dict:
        """
        Demonstrate common min heap operations.
        
        Args:
            nums: List of comparable elements
            
        Returns:
            Dictionary with heap operations results
        """
        heap = self.build_min_heap(nums)
        
        results = {
            'heap': heap,
            'min_element': heap[0] if heap else None,
            'heap_size': len(heap)
        }
        
        # Optional: show how to pop elements
        heap_copy = heap.copy()
        popped = []
        while heap_copy:
            popped.append(heapq.heappop(heap_copy))
        results['sorted_via_heap'] = popped
        
        return results
    
    def find_k_largest_elements(self, nums: list, k: int) -> list:
        """
        Find the k largest elements in a list using a min heap.
        Maintains a min heap of size k, so the smallest of the k largest
        elements is always at the root.
        
        Time Complexity: O(n log k) - iterate through n elements, each operation is O(log k)
        Space Complexity: O(k) - heap stores at most k elements
        
        Args:
            nums: List of comparable elements
            k: Number of largest elements to find
            
        Returns:
            A list containing the k largest elements (not in sorted order)
        """
        if k <= 0 or not nums:
            return []
        
        if k >= len(nums):
            return nums.copy()
        
        # Build min heap with first k elements
        min_heap = nums[:k]
        heapq.heapify(min_heap)
        
        # Process remaining elements
        for num in nums[k:]:
            # If current number is larger than the smallest in heap, replace it
            if num > min_heap[0]:
                heapq.heapreplace(min_heap, num)
        
        return min_heap
    
    def find_k_largest_elements_sorted(self, nums: list, k: int) -> list:
        """
        Find the k largest elements in a list and return them sorted in descending order.
        
        Time Complexity: O(n log k + k log k) - building heap is O(n log k), sorting is O(k log k)
        Space Complexity: O(k)
        
        Args:
            nums: List of comparable elements
            k: Number of largest elements to find
            
        Returns:
            A sorted list of k largest elements in descending order
        """
        min_heap = self.find_k_largest_elements(nums, k)
        return sorted(min_heap, reverse=True)
    
    def heap_k_largest_with_heapq(self, nums: list, k: int) -> list:
        """
        Find the k largest elements using heapq.nlargest() built-in function.
        This is a convenient wrapper around the efficient heapq implementation.
        
        Time Complexity: O(n log k)
        Space Complexity: O(k)
        
        Args:
            nums: List of comparable elements
            k: Number of largest elements to find
            
        Returns:
            A list of k largest elements in descending order
        """
        if k <= 0 or not nums:
            return []
        
        return heapq.nlargest(k, nums)
    
    def longest_subsequence_with_diff_limit(self, nums: list, k: int) -> int:
        """
        Find the longest subsequence that is strictly increasing and 
        the difference between adjacent elements is at most k.
        
        Dynamic Programming approach:
        - dp[value] = length of longest subsequence ending at that value
        - For each number, find the max length among all previous values in range [num-k, num-1]
        
        Time Complexity: O(n²) in worst case, but can be optimized to O(n log n) with segment tree
        Space Complexity: O(n)
        
        Args:
            nums: List of integers
            k: Maximum allowed difference between adjacent elements
            
        Returns:
            Length of the longest valid subsequence
            
        Example:
            nums = [4,2,1,4,3,4,5,8,15], k = 3
            Output: 5 (subsequence: [1,3,4,5,8])
        """
        if not nums:
            return 0
        
        # dp[value] = longest subsequence ending at this value
        dp = {}
        
        for num in nums:
            # Find the maximum length of subsequence ending at any value in [num-k, num-1]
            # We need strictly increasing, so we look at values < num
            # And the difference should be at most k, so we look at values >= num-k
            max_length = 0
            
            # Check all values in range [num-k, num-1]
            for prev_value in range(max(0, num - k), num):
                if prev_value in dp:
                    max_length = max(max_length, dp[prev_value])
            
            # Current number extends the best subsequence found
            dp[num] = max_length + 1
        
        return max(dp.values()) if dp else 0
    
    def longest_subsequence_optimized(self, nums: list, k: int) -> int:
        """
        Optimized version using a helper approach with better time complexity.
        This is closer to O(n log n) with a segment tree or balanced tree structure.
        
        For this version, we use a different approach: instead of checking all values
        in a range, we maintain a dictionary and only check values that actually exist
        in the array (values we've seen so far).
        
        Time Complexity: O(n * unique_values) ≈ O(n²) worst case, but O(n log n) average
        Space Complexity: O(n)
        """
        if not nums:
            return 0
        
        # dp[value] = longest subsequence ending at this value
        dp = {}
        
        for num in nums:
            # Find the maximum length among all values in range [num-k, num-1]
            max_length = 0
            
            # Only check values that we've actually seen and are in the valid range
            for prev_val, length in dp.items():
                if num - k <= prev_val < num:
                    max_length = max(max_length, length)
            
            # Current number extends the best subsequence found
            dp[num] = max_length + 1
        
        return max(dp.values()) if dp else 0
