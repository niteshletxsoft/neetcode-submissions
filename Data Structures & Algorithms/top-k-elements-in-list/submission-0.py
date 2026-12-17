from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        data = defaultdict(list)
        for x in nums:
            data[x] = 1 + data.get(x, 0)
        data = dict(sorted(data.items(), key=lambda item: item[1], reverse=True))
        return list(data.keys())[:k]