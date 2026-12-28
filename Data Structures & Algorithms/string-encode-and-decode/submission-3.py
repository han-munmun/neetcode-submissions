class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""

        for s in strs:
            result += str(len(s)) + "#" + s

        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            # Find the position of '#'
            j = i
            while (s[j] != '#'):
                j += 1

            # Get the length
            length = int(s[i:j])

            # Extract the next string
            result.append(s[j+1 : j+length+1])

            # Move i forward
            i = j + 1 + length

        return result