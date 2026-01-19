class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t)>len(s):
            return ""
        #if len(s)==len(t):
         #   return s
        start=0
        end=0
        found=False
        min_len=len(s)
        min_left=0
        min_right=0
        freq={}
        for i in range(len(t)):
            char=t[i]
            freq[char]=freq.get(char,0)+1
        count=len(t)
        while end<len(s):
            char=s[end]
            if char in freq:
                freq[char]-=1
                if freq[char]>=0:
                    count-=1
            while count==0 and start<=end:
                found=True
                cur_len=end+1-start
                if cur_len <=min_len:
                    min_left=start
                    min_right=end
                    min_len=cur_len
                left=s[start]
                if left in freq:
                    freq[left]+=1
                    if freq[left]>=1:
                        count+=1
                start+=1
            end+=1
        return s[min_left:min_right+1] if found else ""
