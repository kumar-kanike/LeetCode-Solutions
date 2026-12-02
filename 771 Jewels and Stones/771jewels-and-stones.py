class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        seen=set()
        for each in jewels:
            seen.add(each)
        i=0
        for each in stones:
            if each in seen:
                i+=1
        return i
