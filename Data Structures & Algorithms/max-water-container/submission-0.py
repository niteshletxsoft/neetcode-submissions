class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0, len(heights) - 1
        max_area = 0
        while l < r:
            max_area = max(max_area, (r - l) * min(heights[l],heights[r]))
            if heights[r] > heights[l]:
                l +=1
            elif heights[r] < heights[l]:
                r -=1
            else:
                if heights[ r - 1] > heights[l + 1]:
                    r -=1
                else:
                    l +=1
        return max_area