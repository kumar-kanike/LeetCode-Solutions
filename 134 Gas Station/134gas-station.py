import numpy 
from typing import List
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        curgain=0
        totgain=0
        ans=0
        for i in range(len(gas)):
            gain=gas[i]-cost[i]
            curgain=curgain+gain
            totgain=totgain+gain
            if curgain<0:
                ans=i+1
                curgain=0
        return ans if totgain>=0 else -1
