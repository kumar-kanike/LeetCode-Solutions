class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        self.d={
            "2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno",
            "7":"pqrs","8":"tuv","9":"wxyz" }
        res=[]
        n=len(digits)
        def backtrack(path,index):
            if len(path)==n:
                res.append("".join(path))
                return
            for each in self.d[digits[index]]:
                path.append(each)
                backtrack(path,index+1)
                path.pop()


        backtrack([],0)
        return res
