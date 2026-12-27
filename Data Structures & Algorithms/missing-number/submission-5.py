class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # expected = 0

        # for i in sorted(nums):
        #     if i == expected:
        #         expected += 1
        #     else:
        #         break

        # return expected


        # ------------------ Using XOR ------------------

        missing = 0

        # Loop through expected numbers
        for i in range(len(nums) + 1):
            missing = missing ^ i
        print(missing)
        # Loop through actual numbers
        for num in nums:
            missing = missing ^ num

        return missing
