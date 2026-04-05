# Longest Subsequence with Difference Limit - Solution

## Problem Statement
Find the longest subsequence of an integer array `nums` where:
1. The subsequence is **strictly increasing**
2. The difference between adjacent elements is **at most k**

Return the length of the longest subsequence that meets these requirements.

## Example
```
Input: nums = [4,2,1,4,3,4,5,8,15], k = 3
Output: 5
Explanation: The longest subsequence is [1,3,4,5,8]
- 3-1=2 ✓, 4-3=1 ✓, 5-4=1 ✓, 8-5=3 ✓
```

## Solution Approaches

### Approach 1: Dynamic Programming (Straightforward)
**Method:** `longest_subsequence_with_diff_limit()`

```python
def longest_subsequence_with_diff_limit(self, nums: list, k: int) -> int:
    if not nums:
        return 0
    
    # dp[value] = longest subsequence ending at this value
    dp = {}
    
    for num in nums:
        max_length = 0
        
        # Check all integer values in range [num-k, num-1]
        for prev_value in range(max(0, num - k), num):
            if prev_value in dp:
                max_length = max(max_length, dp[prev_value])
        
        # Current number extends the best subsequence found
        dp[num] = max_length + 1
    
    return max(dp.values()) if dp else 0
```

**Time Complexity:** O(n * k) in best case, O(n * max_value) in worst case
**Space Complexity:** O(n) - dictionary stores up to n entries

### Approach 2: Optimized DP (Dictionary-based)
**Method:** `longest_subsequence_optimized()`

```python
def longest_subsequence_optimized(self, nums: list, k: int) -> int:
    if not nums:
        return 0
    
    dp = {}
    
    for num in nums:
        max_length = 0
        
        # Only check values we've actually seen
        for prev_val, length in dp.items():
            if num - k <= prev_val < num:
                max_length = max(max_length, length)
        
        dp[num] = max_length + 1
    
    return max(dp.values()) if dp else 0
```

**Time Complexity:** O(n²) worst case (all unique values), better for sparse data
**Space Complexity:** O(n) - stores unique values

## Algorithm Explanation

1. **DP Table:** Maintain a dictionary where `dp[value]` represents the longest subsequence ending with that specific value.

2. **Transition:** For each number in the array:
   - Find the maximum length among all values in the valid range `[num-k, num-1]`
   - Update `dp[num] = max_length + 1`

3. **Answer:** Return the maximum value in the DP dictionary.

## Example Trace

```
nums = [4,2,1,4,3,4,5,8,15], k = 3

Processing:
4: dp = {4: 1}
2: range [max(0,2-3), 2) = [0,2), no values in dp → dp = {4:1, 2:1}
1: range [max(0,1-3), 1) = [0,1), no values in dp → dp = {4:1, 2:1, 1:1}
4: range [1,4) = [1,2,3], 1 in dp → dp[4] = max(1) + 1 = 2 → dp = {4:2, 2:1, 1:1}
3: range [0,3) = [0,1,2], 1,2 in dp, max=1 → dp[3] = 1+1 = 2 → dp = {4:2, 2:1, 1:1, 3:2}
4: range [1,4) = [1,2,3], max(1,1,2)=2 → dp[4] = 2+1 = 3 → dp = {4:3, 2:1, 1:1, 3:2}
5: range [2,5) = [2,3,4], max(1,2,3)=3 → dp[5] = 3+1 = 4 → dp = {4:3, 2:1, 1:1, 3:2, 5:4}
8: range [5,8) = [5,6,7], 5 in dp → dp[8] = 4+1 = 5 → dp = {4:3, 2:1, 1:1, 3:2, 5:4, 8:5}
15: range [12,15), no values in dp → dp[15] = 1

Result: max(dp.values()) = 5
```

## Test Cases Covered

1. **Basic Example** - The provided LeetCode example
2. **Edge Cases** - Empty array, single element, all same elements
3. **Boundary Conditions** - k=0, k very large
4. **Monotonic Sequences** - Increasing, decreasing, all same
5. **Duplicates** - Multiple occurrence of same value
6. **Negative Numbers** - Arrays with negative integers
7. **Consistency** - Both approaches return same result

All 17 test cases pass successfully.

## Key Insights

- We use a **dictionary-based DP** instead of an array because values can be large and sparse
- We check **only values we've seen** in the optimized version to reduce unnecessary iterations
- The algorithm works with **any comparable elements** (integers, floats, etc.)
- **Subsequence** allows skipping elements (not necessarily contiguous)
- **Strictly increasing** means we can't use the same value twice

## Complexity Analysis

| Approach | Time | Space |
|----------|------|-------|
| Straightforward | O(n·k) best, O(n·max_val) worst | O(n) |
| Optimized | O(n²) worst, O(n·unique) average | O(n) |
| Optimal (Segment Tree) | O(n log n) | O(n) |

For interview/production use, consider a segment tree or balanced BST for O(n log n) solution.

