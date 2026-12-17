class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = {}
        suffix = {}
        product = []
        i = 0
        j = len(nums) -1
        for x in range(len(nums)):
            if i > 0 or j < len(nums) -1:
                if i == 1:
                    prefix[i] = nums[0]
                else:
                    prefix[i] = nums[i-1]* prefix[i-1]
                if j == len(nums) -2:
                    suffix[j] = nums[-1]
                else:
                    suffix[j] = nums[j+1]* suffix[j+1]
            else:
                prefix[i] = 1
                suffix[j] = 1
            i+=1
            j-=1
        for i in range(len(nums)):
            product.append(prefix[i] * suffix[i])
        return product