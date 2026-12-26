class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = r = 0
        m_list = []
        dq = deque()
        while r < len(nums):
            # When the dq is not empty and the last entered element is smaller than the upcoming number
            # We will remove all the indices of the numbers which are smaller than the upcoming number
            while dq and nums[dq[-1]] < nums[r]:
                n = dq.pop()
            # Append the upcoming number's index into the deque
            dq.append(r)
            # Remove the indices from left if the indices is out of bound the window size
            if l > dq[0]:
                n = dq.popleft()
            # get the top left indices from the queue to the max list as the top left will be the index of the maximum
            # number in the window as we are adding in decreasing order and removing all the elements if the upcoming is greater
            # than the existing numbers
            if r + 1 >= k:
                m_list.append(nums[dq[0]])
                l +=1
            r +=1
        return m_list