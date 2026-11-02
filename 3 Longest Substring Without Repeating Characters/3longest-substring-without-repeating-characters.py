class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq={}
        start=0
        maxlen=0
        for end in range(len(s)):
            char=s[end]
            freq[char]=freq.get(char,0)+1
            while freq[char]>1:
                left=s[start]
                freq[left]-=1
                start+=1
            maxlen=max(maxlen,end-start+1)
        return maxlen