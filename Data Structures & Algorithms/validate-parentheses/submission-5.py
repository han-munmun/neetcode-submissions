class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for char in s:
            if char == '}' and len(stack) > 0 and stack.pop() == '{':
                continue
            elif char == ']' and len(stack) > 0 and stack.pop() == '[':
                continue
            elif char == ')' and len(stack) > 0 and stack.pop() == '(':
                continue
            elif char in ['(', '{', '[']:
                stack.append(char)
            else:
                return False

        if len(stack) == 0:
            return True
        return False
                
