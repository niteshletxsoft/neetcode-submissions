import bisect

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # as nums is nondecreasing, we can use binary search
        #   right-most -> highest value
        #   left-most -> lower value
        # two pointers, from either end.
        
        def find_upper(lt, rt):
            subi = bisect.bisect_left(nums[lt:rt], target - nums[rt]) - 1
            # print('upper', lt, subi, nums[lt:rt], target - nums[rt])
            return lt + subi
            limit = target - nums[rt]
            while lt < rt:
                md = lt + math.ceil((rt-lt)/2)
                if nums[md] == limit:
                    return md
                elif nums[md] < limit:
                    lt = md
                else:
                    rt = md-1
            return lt
        
        def find_lower(lt, rt):
            subi = bisect.bisect_right(nums[lt:rt], target - nums[lt])
            # print('lower', lt, subi, nums[lt:rt], target - nums[lt])
            return lt + subi
            limit = target - nums[lt]
            while lt < rt:
                md = lt + (rt-lt)//2
                if nums[md] == limit:
                    return md
                elif nums[md] < limit:
                    lt = md+1
                else:
                    rt = md
            return rt

        l, r = 0, len(nums)-1

        while l < r:
            s = nums[l] + nums[r]
            if s == target:
                return [l+1,r+1]
            elif s < target:
                # l += 1
                l = find_upper(l, r)
                if nums[l] + nums[r] == target:
                    return [l+1, r+1]
                else:
                    l += 1
            else:
                # r -= 1
                r = find_lower(l, r)
                if nums[l] + nums[r] == target:
                    return [l+1, r+1]
                else:
                    r -= 1
        
        raise ValueError('No solution')
