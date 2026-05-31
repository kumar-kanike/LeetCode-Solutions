class Solution:
    def merge(self,  intervals: List[List[int]]) -> List[List[int]]:
        nums=intervals
        nums.sort()

        res = []

        left_min = nums[0][0]
        left_max = nums[0][1]

        for i in range(1, len(nums)):

            right_min = nums[i][0]
            right_max = nums[i][1]

            # overlap
            if left_max >= right_min:
                left_max = max(left_max, right_max)

            else:
                res.append([left_min, left_max])

                left_min = right_min
                left_max = right_max

        # add last interval
        res.append([left_min, left_max])

        return res