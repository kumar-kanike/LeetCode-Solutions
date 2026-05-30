class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        i = 0
        j = k
        n = len(nums)

        summ = 0
        for x in range(i, j):   
            summ += nums[x]

        res = summ  

        while j < n:  
            summ -= nums[i]
            summ += nums[j]

            i += 1
            j += 1

            if summ > res:
                res = summ

        return res / k   