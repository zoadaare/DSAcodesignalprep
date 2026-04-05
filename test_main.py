import pytest
from main import solution
from queues_heaps import build_min_heap_from_list, build_min_heap_push, find_k_largest, find_k_largest_priority, priority_queue_example


class TestSolution:
    """Test cases for the solution class"""
    
    @pytest.fixture
    def sol(self):
        """Create a solution instance for testing"""
        return solution()
    
    def test_has_dups_with_duplicates(self, sol):
        """Test that duplicates are correctly detected"""
        assert sol.has_dups([1, 2, 2, 3]) is True
        assert sol.has_dups([0, 4, 4, 0, 0]) is True
        assert sol.has_dups(['a', 'b', 'a']) is True
    
    def test_has_dups_without_duplicates(self, sol):
        """Test arrays without duplicates return False"""
        assert sol.has_dups([1, 2, 3, 4]) is False
        assert sol.has_dups([0]) is False
        assert sol.has_dups(['a', 'b', 'c']) is False
    
    def test_has_dups_empty_array(self, sol):
        """Test empty array has no duplicates"""
        assert sol.has_dups([]) is False
    
    def test_has_dups_single_element(self, sol):
        """Test single element array has no duplicates"""
        assert sol.has_dups([42]) is False
    
    def test_has_dups_all_same_elements(self, sol):
        """Test array with all identical elements"""
        assert sol.has_dups([5, 5, 5, 5]) is True
    
    def test_build_min_heap_basic(self, sol):
        """Test basic min heap construction"""
        result = sol.build_min_heap([3, 1, 4, 1, 5, 9, 2, 6])
        # Verify heap property: parent <= children
        for i in range(len(result)):
            left_child_idx = 2 * i + 1
            right_child_idx = 2 * i + 2
            if left_child_idx < len(result):
                assert result[i] <= result[left_child_idx]
            if right_child_idx < len(result):
                assert result[i] <= result[right_child_idx]
    
    def test_build_min_heap_empty(self, sol):
        """Test min heap with empty list"""
        assert sol.build_min_heap([]) == []
    
    def test_build_min_heap_single_element(self, sol):
        """Test min heap with single element"""
        assert sol.build_min_heap([42]) == [42]
    
    def test_build_min_heap_manual(self, sol):
        """Test manual min heap construction"""
        result = sol.build_min_heap_manual([3, 1, 4, 1, 5, 9, 2, 6])
        # Verify heap property
        for i in range(len(result)):
            left_child_idx = 2 * i + 1
            right_child_idx = 2 * i + 2
            if left_child_idx < len(result):
                assert result[i] <= result[left_child_idx]
            if right_child_idx < len(result):
                assert result[i] <= result[right_child_idx]
    
    def test_get_min_heap_operations(self, sol):
        """Test min heap operations"""
        result = sol.get_min_heap_operations([5, 3, 7, 1, 9, 2])
        
        # Check that minimum element is at the root
        assert result['min_element'] == 1
        
        # Check heap size
        assert result['heap_size'] == 6
        
        # Check that sorted_via_heap is in ascending order
        assert result['sorted_via_heap'] == sorted([5, 3, 7, 1, 9, 2])
    
    def test_find_k_largest_elements_basic(self, sol):
        """Test finding k largest elements"""
        nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        result = sol.find_k_largest_elements(nums, 3)
        
        # Check that we have exactly k elements
        assert len(result) == 3
        
        # Check that all returned elements are in the top 3 (9, 6, 5)
        assert set(result) == {5, 6, 9}
    
    def test_find_k_largest_elements_k_equals_n(self, sol):
        """Test when k equals the length of the list"""
        nums = [1, 2, 3, 4, 5]
        result = sol.find_k_largest_elements(nums, 5)
        
        assert set(result) == set(nums)
        assert len(result) == 5
    
    def test_find_k_largest_elements_k_greater_than_n(self, sol):
        """Test when k is greater than the length of the list"""
        nums = [1, 2, 3]
        result = sol.find_k_largest_elements(nums, 10)
        
        assert set(result) == set(nums)
        assert len(result) == 3
    
    def test_find_k_largest_elements_k_zero(self, sol):
        """Test when k is zero"""
        nums = [1, 2, 3, 4, 5]
        result = sol.find_k_largest_elements(nums, 0)
        
        assert result == []
    
    def test_find_k_largest_elements_empty_list(self, sol):
        """Test with empty list"""
        result = sol.find_k_largest_elements([], 3)
        
        assert result == []
    
    def test_find_k_largest_elements_single_element(self, sol):
        """Test with single element list"""
        result = sol.find_k_largest_elements([42], 1)
        
        assert result == [42]
    
    def test_find_k_largest_elements_sorted(self, sol):
        """Test finding k largest elements sorted in descending order"""
        nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        result = sol.find_k_largest_elements_sorted(nums, 3)
        
        # Check that result is sorted in descending order
        assert result == sorted(result, reverse=True)
        
        # Check that we have the top 3 elements: 9, 6, 5
        assert result == [9, 6, 5]
    
    def test_find_k_largest_elements_sorted_empty(self, sol):
        """Test sorted k largest with empty list"""
        result = sol.find_k_largest_elements_sorted([], 3)
        
        assert result == []
    
    def test_heap_k_largest_with_heapq(self, sol):
        """Test finding k largest using heapq.nlargest"""
        nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        result = sol.heap_k_largest_with_heapq(nums, 4)
        
        # Check that we have exactly k elements
        assert len(result) == 4
        
        # Check that result is sorted in descending order
        assert result == sorted(result, reverse=True)
        
        # Check that we have the top 4: 9, 6, 5, 5
        assert result == [9, 6, 5, 5]
    
    def test_heap_k_largest_with_heapq_duplicates(self, sol):
        """Test finding k largest with duplicate values"""
        nums = [5, 5, 5, 5, 1]
        result = sol.heap_k_largest_with_heapq(nums, 3)
        
        assert len(result) == 3
        assert result == [5, 5, 5]
    
    def test_k_largest_consistency(self, sol):
        """Test that all three methods return the same elements (though possibly different order)"""
        nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        k = 4
        
        result1 = set(sol.find_k_largest_elements(nums, k))
        result2 = set(sol.find_k_largest_elements_sorted(nums, k))
        result3 = set(sol.heap_k_largest_with_heapq(nums, k))
        
        # All three methods should return the same elements
        assert result1 == result2 == result3


class TestQueuesHeaps:
    """Test cases for heaps and queues operations in queues_heaps.py"""

    def test_build_min_heap_basic(self):
        """Test basic min heap construction using heapify"""
        result = build_min_heap_from_list([3, 1, 4, 1, 5, 9, 2, 6])
        # Verify heap property: parent <= children
        for i in range(len(result)):
            left_child_idx = 2 * i + 1
            right_child_idx = 2 * i + 2
            if left_child_idx < len(result):
                assert result[i] <= result[left_child_idx]
            if right_child_idx < len(result):
                assert result[i] <= result[right_child_idx]

    def test_build_min_heap_empty(self):
        """Test min heap with empty list"""
        assert build_min_heap_from_list([]) == []

    def test_build_min_heap_single_element(self):
        """Test min heap with single element"""
        assert build_min_heap_from_list([42]) == [42]

    def test_build_min_heap_push_basic(self):
        """Test min heap construction by pushing elements one by one"""
        result = build_min_heap_push([3, 1, 4, 1, 5, 9, 2, 6])
        # Verify heap property
        for i in range(len(result)):
            left_child_idx = 2 * i + 1
            right_child_idx = 2 * i + 2
            if left_child_idx < len(result):
                assert result[i] <= result[left_child_idx]
            if right_child_idx < len(result):
                assert result[i] <= result[right_child_idx]

    def test_build_min_heap_push_empty(self):
        """Test push-based min heap with empty list"""
        assert build_min_heap_push([]) == []

    def test_find_k_largest_basic(self):
        """Test finding k largest elements using min heap"""
        nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        result = find_k_largest(nums, 3)
        
        # Check that we have exactly k elements
        assert len(result) == 3
        
        # Check that all returned elements are in the top 3 (9, 6, 5)
        assert set(result) == {5, 6, 9}
        
        # Check that result is sorted in descending order
        assert result == sorted(result, reverse=True)

    def test_find_k_largest_k_equals_n(self):
        """Test when k equals the length of the list"""
        nums = [1, 2, 3, 4, 5]
        result = find_k_largest(nums, 5)
        
        assert result == [5, 4, 3, 2, 1]

    def test_find_k_largest_k_greater_than_n(self):
        """Test when k is greater than the length of the list"""
        nums = [1, 2, 3]
        result = find_k_largest(nums, 10)
        
        assert result == [3, 2, 1]

    def test_find_k_largest_k_zero(self):
        """Test when k is zero"""
        nums = [1, 2, 3, 4, 5]
        result = find_k_largest(nums, 0)
        
        assert result == []

    def test_find_k_largest_empty_list(self):
        """Test with empty list"""
        result = find_k_largest([], 3)
        
        assert result == []

    def test_find_k_largest_single_element(self):
        """Test with single element list"""
        result = find_k_largest([42], 1)
        
        assert result == [42]

    def test_priority_queue_example(self):
        """Test priority queue example for max heap simulation"""
        result = priority_queue_example()
        assert result == [5, 4, 3, 1, 1]

    def test_find_k_largest_priority_basic(self):
        """Test finding k largest elements using priority queue"""
        nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        result = find_k_largest_priority(nums, 3)
        
        # Check that we have exactly k elements
        assert len(result) == 3
        
        # Check that all returned elements are in the top 3 (9, 6, 5)
        assert set(result) == {5, 6, 9}
        
        # Check that result is sorted in descending order
        assert result == sorted(result, reverse=True)

    def test_find_k_largest_priority_k_equals_n(self):
        """Test when k equals the length of the list"""
        nums = [1, 2, 3, 4, 5]
        result = find_k_largest_priority(nums, 5)
        
        assert result == [5, 4, 3, 2, 1]

    def test_find_k_largest_priority_k_greater_than_n(self):
        """Test when k is greater than the length of the list"""
        nums = [1, 2, 3]
        result = find_k_largest_priority(nums, 10)
        
        assert result == [3, 2, 1]

    def test_find_k_largest_priority_k_zero(self):
        """Test when k is zero"""
        nums = [1, 2, 3, 4, 5]
        result = find_k_largest_priority(nums, 0)
        
        assert result == []

    def test_find_k_largest_priority_empty_list(self):
        """Test with empty list"""
        result = find_k_largest_priority([], 3)
        
        assert result == []

    def test_find_k_largest_priority_single_element(self):
        """Test with single element list"""
        result = find_k_largest_priority([42], 1)
        
        assert result == [42]

    def test_find_k_largest_priority_duplicates(self):
        """Test finding k largest with duplicate values using priority queue"""
        nums = [5, 5, 5, 5, 1]
        result = find_k_largest_priority(nums, 3)
        
        assert len(result) == 3
        assert result == [5, 5, 5]

    def test_find_k_largest_priority_consistency(self):
        """Test that priority queue and heap versions return same results"""
        nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
        k = 4
        
        result1 = set(find_k_largest(nums, k))
        result2 = set(find_k_largest_priority(nums, k))
        
        # Both methods should return the same elements
        assert result1 == result2


class TestLongestSubsequenceWithDiffLimit:
    """Test cases for longest subsequence with difference limit problem"""
    
    @pytest.fixture
    def sol(self):
        """Create a solution instance for testing"""
        return solution()
    
    def test_longest_subsequence_example_case(self, sol):
        """Test the provided example case"""
        nums = [4, 2, 1, 4, 3, 4, 5, 8, 15]
        k = 3
        result = sol.longest_subsequence_with_diff_limit(nums, k)
        
        # Expected: [1, 3, 4, 5, 8] with length 5
        assert result == 5
    
    def test_longest_subsequence_single_element(self, sol):
        """Test with single element"""
        assert sol.longest_subsequence_with_diff_limit([5], 3) == 1
    
    def test_longest_subsequence_empty_array(self, sol):
        """Test with empty array"""
        assert sol.longest_subsequence_with_diff_limit([], 3) == 0
    
    def test_longest_subsequence_k_zero(self, sol):
        """Test when k is 0 - only consecutive integers"""
        nums = [1, 2, 3, 4, 5]
        result = sol.longest_subsequence_with_diff_limit(nums, 0)
        # With k=0, difference must be 0, which contradicts strictly increasing
        # So the answer is 1 (any single element)
        assert result == 1
    
    def test_longest_subsequence_k_one(self, sol):
        """Test when k is 1"""
        nums = [1, 2, 3, 4, 5]
        result = sol.longest_subsequence_with_diff_limit(nums, 1)
        # [1,2,3,4,5] is strictly increasing with diff=1, so all 5 elements
        assert result == 5
    
    def test_longest_subsequence_all_same(self, sol):
        """Test with all same elements"""
        nums = [5, 5, 5, 5]
        result = sol.longest_subsequence_with_diff_limit(nums, 3)
        # Can only pick one element since we need strictly increasing
        assert result == 1
    
    def test_longest_subsequence_decreasing(self, sol):
        """Test with decreasing sequence"""
        nums = [5, 4, 3, 2, 1]
        result = sol.longest_subsequence_with_diff_limit(nums, 5)
        # Decreasing sequence, can only pick 1 element
        assert result == 1
    
    def test_longest_subsequence_large_k(self, sol):
        """Test with large k value"""
        nums = [1, 10, 100, 1000]
        result = sol.longest_subsequence_with_diff_limit(nums, 1000)
        # All elements can be included
        assert result == 4
    
    def test_longest_subsequence_gaps(self, sol):
        """Test with gaps in the sequence"""
        nums = [1, 5, 9, 13, 17]  # gap of 4 between each
        result = sol.longest_subsequence_with_diff_limit(nums, 3)
        # Can only pick one element since gap > k
        assert result == 1
    
    def test_longest_subsequence_mixed(self, sol):
        """Test with mixed values"""
        nums = [1, 3, 4, 5, 7, 8, 9]
        result = sol.longest_subsequence_with_diff_limit(nums, 2)
        # All elements form a valid sequence:
        # 1->3: diff=2, 3->4: diff=1, 4->5: diff=1, 5->7: diff=2, 7->8: diff=1, 8->9: diff=1
        assert result == 7
    
    def test_longest_subsequence_optimized_example(self, sol):
        """Test optimized version with example case"""
        nums = [4, 2, 1, 4, 3, 4, 5, 8, 15]
        k = 3
        result = sol.longest_subsequence_optimized(nums, k)
        
        # Should get same result as non-optimized version
        assert result == 5
    
    def test_longest_subsequence_optimized_single(self, sol):
        """Test optimized version with single element"""
        assert sol.longest_subsequence_optimized([10], 5) == 1
    
    def test_longest_subsequence_optimized_empty(self, sol):
        """Test optimized version with empty array"""
        assert sol.longest_subsequence_optimized([], 5) == 0
    
    def test_longest_subsequence_duplicates(self, sol):
        """Test with duplicate values"""
        nums = [1, 2, 2, 3, 4]
        result = sol.longest_subsequence_with_diff_limit(nums, 1)
        # [1, 2, 3, 4] - we can pick either 2
        assert result == 4
    
    def test_longest_subsequence_consistency(self, sol):
        """Test that both methods return the same result"""
        test_cases = [
            ([4, 2, 1, 4, 3, 4, 5, 8, 15], 3),
            ([1, 2, 3, 4, 5], 1),
            ([1, 5, 9, 13], 3),
            ([10, 11, 12, 1, 2, 3], 2),
        ]
        
        for nums, k in test_cases:
            result1 = sol.longest_subsequence_with_diff_limit(nums, k)
            result2 = sol.longest_subsequence_optimized(nums, k)
            assert result1 == result2, f"Results differ for nums={nums}, k={k}"
    
    def test_longest_subsequence_negative_numbers(self, sol):
        """Test with negative numbers"""
        nums = [-5, -3, -1, 0, 2, 4]
        result = sol.longest_subsequence_with_diff_limit(nums, 2)
        # Tracing through with k=2:
        # -5: dp[-5] = 1
        # -3: range [-7, -3) includes -5, dp[-3] = 2
        # -1: range [-3, -1) includes -3, dp[-1] = 3  
        # 0: range [-2, 0) does NOT include -1 or others satisfying condition, dp[0] = 1
        # 2: range [0, 2) includes 0, dp[2] = 2
        # 4: range [2, 4) includes 2, but also need to check which gives max
        # Result should be 3 (from [-5, -3, -1])
        assert result == 3
    
    def test_longest_subsequence_large_numbers(self, sol):
        """Test with large numbers"""
        nums = [1000, 1001, 1002, 1003]
        result = sol.longest_subsequence_with_diff_limit(nums, 1)
        # All consecutive with diff=1
        assert result == 4


