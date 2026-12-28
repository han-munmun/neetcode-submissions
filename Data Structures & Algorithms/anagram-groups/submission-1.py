class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_dict = {}

        for s in strs:
            key = ''.join(sorted(s))

            if key in anagrams_dict:
                anagrams_dict[key].append(s)
            else:
                anagrams_dict[key] = [s]

        return list(anagrams_dict.values())