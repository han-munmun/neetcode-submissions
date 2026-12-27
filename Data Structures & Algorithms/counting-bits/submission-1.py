class Solution:
    def countBits(self, n: int) -> List[int]:
        counter_list = []

        for i in range(0, n + 1):
            num = i
            counter = 0
            
            while num:
                if num & 1:
                    counter += 1
                num = num >> 1
            
            counter_list.append(counter)
        
        return counter_list
        