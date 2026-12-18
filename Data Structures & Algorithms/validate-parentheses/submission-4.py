class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s: 
            stack.append(c)
            if stack and ((c == ']' and stack[-1] == '[') or (c == '}' and stack[-1] == '{') or (c == ')' and stack[-1] == '(' )):
                stack.pop()
                stack.pop()
        if not stack:
            return True
        return False
