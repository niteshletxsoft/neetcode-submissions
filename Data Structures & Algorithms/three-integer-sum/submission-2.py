class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        data = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            else:
                x, y = i + 1, len(nums) - 1
                while x < y:
                    sum = nums[i] + nums[x] + nums [y]
                    if sum > 0:
                        y -=1
                    elif sum < 0:
                        x +=1
                    else:
                        data.append([nums[i], nums[x], nums[y]])
                        x +=1
                        while x < y and nums[x] == nums[x - 1]:
                            x +=1
        return data