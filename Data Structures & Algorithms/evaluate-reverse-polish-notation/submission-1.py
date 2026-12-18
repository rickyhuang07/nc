class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range (len(tokens) - 1, -1, -1):
            stack.append(tokens[i])
        print(stack)
        while len(stack) > 1:
            if stack[-3] == "+":
                res = stack[-1] + stack[-2]
            elif stack[-3] == "-":
                res = stack[-1] - stack[-2]
            elif stack[-3] == "*":
                res = stack[-1] * stack[-2]
            elif stack[-3] == "/":
                res = stack[-1] // stack[-2]
            stack.pop()
            stack.pop()
            stack.pop()
            stack.append(res)
        return stack[0]
            

        