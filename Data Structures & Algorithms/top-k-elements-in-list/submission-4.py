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
        
        

               
         