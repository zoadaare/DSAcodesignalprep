from main import solution

# Quick verification of the longest subsequence solution
sol = solution()

test_cases = [
    ([4, 2, 1, 4, 3, 4, 5, 8, 15], 3, 5),
    ([1, 2, 3, 4, 5], 1, 5),
    ([5, 4, 3, 2, 1], 5, 1),
    ([], 3, 0),
    ([10], 5, 1),
]

print("=" * 60)
print("LONGEST SUBSEQUENCE WITH DIFF LIMIT - VERIFICATION")
print("=" * 60)

all_pass = True
for nums, k, expected in test_cases:
    result1 = sol.longest_subsequence_with_diff_limit(nums, k)
    result2 = sol.longest_subsequence_optimized(nums, k)
    
    status = "✅ PASS" if result1 == expected and result2 == expected else "❌ FAIL"
    if result1 != expected or result2 != expected:
        all_pass = False
    
    print(f"{status} | nums={str(nums):40} k={k} | Expected: {expected}, Got: {result1}/{result2}")

print("=" * 60)
print(f"Overall: {'✅ All Tests Passed!' if all_pass else '❌ Some Tests Failed'}")
print("=" * 60)

