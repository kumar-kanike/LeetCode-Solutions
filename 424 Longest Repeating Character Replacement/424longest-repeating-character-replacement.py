class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        start=0
        maxlen=0
        maxcount=0
        freq={}
        for end in range(len(s)):
            char=s[end]
            freq[char]=freq.get(char,0)+1
            maxcount=max(maxcount,freq[char])
            if (end-start+1)-maxcount>k:
                left=s[start]
                freq[left]-=1
                start+=1
            maxlen=max(maxlen,end-start+1)
        return maxlen
