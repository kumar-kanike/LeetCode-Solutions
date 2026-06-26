class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        d={}
        freq=Counter(s)
        final_freq=Counter(target)
        ans=float('inf')
        for ch,count in final_freq.items():
            ans=min(ans,freq[ch]//count)
        return ans 
