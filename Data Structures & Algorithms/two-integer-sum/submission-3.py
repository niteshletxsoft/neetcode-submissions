class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            j = store.get(diff)
            if(j != None and i != j):
                return [j,i]
            else:
                store[nums[i]] = i