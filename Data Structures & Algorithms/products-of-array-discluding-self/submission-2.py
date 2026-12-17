class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = {}
        suffix = {}
        product = []
        n = len(nums)
        prefix[1] = nums[0]
        suffix[n-2] = nums[-1]
        prefix[0] = suffix[n-1] = 1
        for i in range(2, n):
            prefix[i] = nums[i-1]* prefix[i-1]
            suffix[n -1 - i] = nums[n-i]* suffix[n-i]
        for i in range(len(nums)):
            product.append(prefix[i] * suffix[i])
        return product