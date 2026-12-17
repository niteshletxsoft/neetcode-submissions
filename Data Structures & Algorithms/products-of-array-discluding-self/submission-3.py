class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = 1
        product = [1] * n
        suffix = 1
        for i in range(n):
            product[i] = prefix
            prefix *= nums[i]
        for j in range(n-1, -1, -1):
            product[j] = product[j] * suffix
            suffix *= nums[j]
        return product