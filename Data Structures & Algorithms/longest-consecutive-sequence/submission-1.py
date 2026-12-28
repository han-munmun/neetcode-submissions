class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        result = 0

        set_of_nums = set(nums)

        for n in set_of_nums:
            curr = n
            counter = 0
            if (n - 1) not in set_of_nums:
                while(curr in set_of_nums):
                    counter += 1
                    curr += 1
                if counter > result:
                    result = counter

        return result
        