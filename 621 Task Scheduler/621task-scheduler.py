class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d={}
        for each in tasks:
            d[each]=d.get(each,0)+1
        m=max(d.values())
        count=sum(1 for key,val in d.items() if val==m)
        cycles=(n+1)*(m-1)+count
        return max(cycles,len(tasks))