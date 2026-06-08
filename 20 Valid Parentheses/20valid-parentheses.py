class Solution:
    def isValid(self, s: str) -> bool:
        d=False
        stack=[]
        for i in s:
            if i in "[({":
                stack.append(i)
            else:
                if not stack:
                    return False
                if i ==')':
                    if stack.pop() =='(':
                        d=True
                    else:
                        return False

                if i ==']':
                    if stack.pop()=='[':
                        d=True
                    else:
                        return False
                
                if i=='}': 
                    if stack.pop()=='{':
                        d=True
                    else:
                        return False
        return len(stack)==0