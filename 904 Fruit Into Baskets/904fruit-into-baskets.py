class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        start=0
        freq={}
        total=0
        maxlen=0
        for end in range(len(fruits)):
            char=fruits[end]
            freq[char]=freq.get(char,0)+1
            while len(freq)>2:
                left=fruits[start]
                freq[left]-=1
                if freq[left]==0:
                    del freq[left]
                start += 1
            maxlen=max(maxlen,end-start+1)
        return maxlen