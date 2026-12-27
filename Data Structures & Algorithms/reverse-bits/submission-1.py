class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0

        for i in range(32):

            # 1. Get the last bit
            last_bit = n & 1

            # 2. Shift result left
            result = result << 1

            # 3. Add the extracted bit
            result = result | last_bit

            # 4. Shift n right
            n = n >> 1

        return result
        