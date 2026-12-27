class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        expected = 0

        for i in sorted(nums):
            if i == expected:
                expected += 1
            else:
                break

        return expected