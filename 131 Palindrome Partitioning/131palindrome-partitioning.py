class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def isPalindrome(sub):
            return sub == sub[::-1]
        res=[]
        def backtrack(path,rem):
            if not rem:
                res.append(path[:])
                return 
            for i in range(1,len(rem)+1):
                strr=rem[:i]
                if not isPalindrome(strr):
                    continue
                path.append(strr)
                backtrack(path,rem[i:])
                path.pop()

        backtrack([],s)
        return res