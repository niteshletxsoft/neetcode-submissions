class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new_hash = {}
        for i, n in enumerate(nums):
            if (new_hash.get(n) == None):
                new_hash[n] = 1
            else:
                return True
        return False