class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        need=Counter(s1)
        freq={}
        res=False
        start=0 
        for end in range(len(s2)):
            char=s2[end]
            freq[char]=freq.get(char,0)+1
            if end-start+1>len(s1):
                left=s2[start]
                freq[left] -=1
                if freq[left]==0:
                    del freq[left]
                start+=1
            if freq==need:
                res=True
        return res