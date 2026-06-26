class Solution:
    def dailyTemperatures(self, tem: List[int]) -> List[int]:
        ans = [0] * len(tem)
        stack = []  

        def mon(topval, curval):
            return curval > topval

        for i in range(len(tem)):
            curval = tem[i]

            while stack and mon(tem[stack[-1]], curval):
                idx = stack.pop()
                ans[idx] = i - idx

            stack.append(i)

        return ans