class Solution:
    def runningSum(self, nums):
        ans = []
        total = 0

        for i in nums:
            total = total + i
            ans.append(total)

        return ans
        