class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = ''.join(char for char in s if char.isalnum())
        
        s_list = list(s)

        i = 0
        j = len(s_list) - 1
        while (i < j):
            if (s_list[i] == s_list[j]):      
                i += 1
                j -= 1
            else:
                return False

        return True