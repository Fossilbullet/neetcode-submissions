class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        stack = []
        hashm = {")": "(", "]": "[", "}": "{"}

        for i in s:
            if i == ')' or i == ']' or i =='}':
                if len(stack) == 0 or hashm[i] != stack.pop():
                    return False
            else:
                stack.append(i)
        
        return len(stack) == 0
            