class Solution:
    def trap(self, height: List[int]) -> int:
        abs_max = max(height)
        abs_sum = sum(height)
        total = abs_max * len(height) - abs_sum

        l, r = 0, len(height) - 1
        left_max = height[l]
        right_max = height[r]
        while True:
            if left_max < abs_max:
                left_max = max(left_max, height[l])
                empty = abs_max - left_max
                total -= empty
                l +=1
            if right_max < abs_max:
                right_max = max(right_max, height[r])
                empty = abs_max - right_max
                total -= empty
                r -=1
            if (left_max == right_max == abs_max):
                return total