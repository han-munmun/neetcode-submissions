class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        shift_left = [1]

        for n in nums:
            shift_left.append(shift_left[-1] * n)

        shift_right = [1]

        for n in nums[::-1]:
            shift_right.append(shift_right[-1] * n)

        result = []

        for i in range(len(nums)):
            result.append(shift_left[i] * shift_right[len(nums) - i - 1])

        return result