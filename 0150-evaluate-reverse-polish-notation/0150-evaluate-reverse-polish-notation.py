class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        arth={
            '+': lambda a,b : a+b,
            '-': lambda a,b : b-a,
            '/': lambda a,b : b/a,
            '*': lambda a,b : a*b
        }
        for each in tokens:
            if each in arth:
                a=int(stack.pop())
                b=int(stack.pop())
                ans=arth[each](a,b)
                print(ans,end=" ")
                stack.append(ans)
            else:
                stack.append(each)
        
        return int(stack[-1])