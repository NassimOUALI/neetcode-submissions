from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        """
        So the obvious solution to this problem is a brute force solution with a complexity of O(n*log(n)) by going through the array and going through the sub array to check the max. but then we could use a deque to keep track of the max and then keep popping them while we're going through it. 
        """
        dq = deque()
        res = []
        l = 0

        for r in range(len(nums)):
            if dq and dq[0] < l:
                dq.popleft()

            while dq and nums[dq[-1]] <= nums[r]:
                dq.pop()

            dq.append(r)

            if (r + 1) >= k:
                res.append(nums[dq[0]])
                l += 1

        return res