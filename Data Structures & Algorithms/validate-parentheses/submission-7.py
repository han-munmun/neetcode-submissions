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

        return len(stack) == 0

# class Solution:
#     def isValid(self, s: str) -> bool:
#         stack = []

#         for char in s:
#             if char == '(':
#                 stack.append(')')
#             elif char == '[':
#                 stack.append(']')
#             elif char == '{':
#                 stack.append('}')
#             elif not stack or stack.pop() != char:
#                 return False

#         return len(stack) == 0
                
