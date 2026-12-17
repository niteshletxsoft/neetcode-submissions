class Solution:
    def trap(self, height: List[int]) -> int:
        x,y = 0, len(height) - 1
        water = 0
        highX = height[0]
        highY = height[y]
        while x < y:
            _min = min(highX, highY)
            if highX > highY:
                water += _min - height[y]
                y -=1
                highY = max(highY, height[y])
            else:
                water += _min - height[x]
                x +=1
                highX = max(highX, height[x])
        return water