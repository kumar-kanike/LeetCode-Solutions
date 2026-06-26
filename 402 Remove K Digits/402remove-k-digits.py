class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if k >= len(num):
            return '0'
        if k == 0:
            return num
        
        stack = []
        for ch in num:
            while stack and k > 0 and stack[-1] > ch :
                stack.pop()
                k -= 1
            stack.append(ch) 
        stack = stack[:len(stack) - k]
        jj = 0
        while jj < len(stack):
            if stack[jj] == "0":
                jj += 1
            else:
                break
        res = "".join(stack[jj:])

        return res if res else "0"