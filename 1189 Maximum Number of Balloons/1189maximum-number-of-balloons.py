class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d={'b':0,'a':0,'l':0,'o':0,'n':0,'s':0}
        
        f = Counter(text)
        return min(f["b"], f["a"], f["l"]//2, f["o"]//2, f["n"])