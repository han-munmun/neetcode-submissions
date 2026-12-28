class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""

        for s in strs:
            # result += str(len(s)) 
            result += 'SOMEUNLIKELYVALUE'
            result += s

        return result

    def decode(self, s: str) -> List[str]:
        return s.split('SOMEUNLIKELYVALUE')[1:]