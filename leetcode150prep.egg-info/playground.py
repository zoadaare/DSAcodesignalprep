from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        def helper(walker: int, head: int) -> int:
            # Base case: reached the end of the list
            if walker >= len(nums) - 1:
                return 0

            walker += 1
            # Found a duplicate
            if nums[walker] != '_' and nums[walker] == nums[head]:
                print(f"{nums[walker]} -> {nums[head]}, removing duplicate")
                nums.pop(walker)
                nums.append("_")
                print(f"{nums} current indices: head:[{head}] walker:[{walker}]")
                walker -= 1
                return 1 + helper(walker, head)  # Count this duplicate and continue
            else:
                # No duplicate, move head to walker position
                head = walker
                return helper(walker, head)

        # Start recursion and return unique count
        original_len = len(nums)
        duplicate_count = helper(0, 0)
        return original_len - duplicate_count

class Solution2:
    def removeDuplicates(self, nums: List[int]) -> int:
        head, walker = 0,0
        counter = 0

        lv_len = len(nums)

        while walker < lv_len - 1:
            walker += 1
            if nums[walker] != '_' and nums[walker] == nums[head]:
                nums.pop(walker)
                #nums[walker] = '_'
                nums.append("_")
                counter += 1
                walker -= 1
                print(nums)
                continue
            head = walker


        return lv_len - counter

    def applyOperations(self, nums: List[int]) -> List[int]:
        n = len(nums)
        print(nums)
        for i in range(n - 1):
            if nums[i] == nums[i + 1]:
                nums[i] = nums[i] * 2
                nums[i + 1] = 0
        print("================================")
        print(nums)

        self.moveZeros(nums)
        return nums

    def moveZeros(self, nums: List[int]) -> None:
        """
        Move all zeros to the end of the array while maintaining the relative order of non-zero elements.
        Do this in-place without making a copy of the array.
        """
        # Pointer for the position to place the next non-zero element
        non_zero_pos = 0

        # Iterate through the array
        for i in range(len(nums)):
            if nums[i] != 0:
                # Swap the current element with the element at non_zero_pos
                nums[non_zero_pos], nums[i] = nums[i], nums[non_zero_pos]
                non_zero_pos += 1

        return nums


if __name__ == "__main__":
    solution = Solution2()
    nums = [0,0,1,1,1,2,2,3,3,4]
    nums2 = [1,2,2,1,1,0]
    nums3 = [0, 0, 2, 0, 1, 4, 0, 6, 0, 4]
    print(solution.removeDuplicates(nums))
    print(solution.applyOperations(nums2))
    # print("Original list:", nums3)
    # solution.moveZeros(nums3)
