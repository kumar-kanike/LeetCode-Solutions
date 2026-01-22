class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p)>len(s):
            return []
        need=Counter(p)
        freq={}
        res=[]
        start=0 
        for end in range(len(s)):
            char=s[end]
            freq[char]=freq.get(char,0)+1
            if end-start+1>len(p):
                left=s[start]
                freq[left] -=1
                if freq[left]==0:
                    del freq[left]
                start+=1
            if freq==need:
                res.append(start)
        return res