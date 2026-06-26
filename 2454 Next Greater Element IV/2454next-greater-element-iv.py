from typing import List

class Solution:
    def secondGreaterElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [-1] * n

        st1 = []   # Waiting for first greater
        st2 = []   # Waiting for second greater

        for i in range(n):
            # Step 1: Resolve second greater
            while st2 and nums[i] > nums[st2[-1]]:
                idx = st2.pop()
                ans[idx] = nums[i]

            # Step 2: Move elements from st1 to st2
            temp = []
            while st1 and nums[i] > nums[st1[-1]]:
                temp.append(st1.pop())

            # Push in reverse order
            while temp:
                st2.append(temp.pop())

            # Step 3: Current element waits for first greater
            st1.append(i)

        return ans