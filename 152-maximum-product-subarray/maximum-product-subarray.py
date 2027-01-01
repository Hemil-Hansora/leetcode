class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        prefix = suffix = 0 
        result = nums[0]
        n = len(nums)

        for i in range(n):
            prefix = (1 if prefix == 0 else prefix) * nums[i]
            suffix = (1 if suffix == 0 else suffix) * nums[n-1-i]
            result = max(result ,prefix , suffix)

        return result
        