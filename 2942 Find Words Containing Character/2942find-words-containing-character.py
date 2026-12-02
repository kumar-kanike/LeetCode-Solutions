class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        s=[]
        i=0
        for each in words:
            if x in each:
                s.append(i)
            i+=1
        return s