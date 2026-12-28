class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}

        for num in nums:
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1

        sorted_counter = sorted(counter.items(), key=lambda x: x[1], reverse=True)

        result = []
        for i in range(0, k):
            result.append(sorted_counter[i][0])

        return result



# class Solution:
#     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
#         counter = {}

#         for num in nums:
#             counter[num] = counter.get(num, 0) + 1

#         buckets = [[] for _ in range(len(nums) + 1)]

#         for num, freq in counter.items():
#             buckets[freq].append(num)

#         result = []

#         for i in range(len(buckets) - 1, 0, -1):
#             for num in buckets[i]:
#                 result.append(num)

#                 if len(result) == k:
#                     return result
