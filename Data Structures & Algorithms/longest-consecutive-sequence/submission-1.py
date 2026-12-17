class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        data = defaultdict(int)
        res = 0
        for num in nums:
            if not data[num]:
                data[num] = data[num - 1] + data[num + 1] + 1
                data[num - data[num - 1]] = data[num]
                data[num + data[num + 1]] = data[num]
                res = max(res, data[num])
        return res