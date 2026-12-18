class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token != "+" and token != "-" and token != "*" and token != "/":
                stack.append(int(token))
            else:
                if token == "+":
                    stack.append(stack.pop() + stack.pop())
                elif token == "-":
                    stack.append(stack.pop() - stack.pop())
                elif token == "*":
                    stack.append(stack.pop() * stack.pop())
                elif token == "/":
                    stack.append(stack.pop() // stack.pop())
        return stack[0]

            
        
            

        