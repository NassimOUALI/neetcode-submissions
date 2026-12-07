class Solution:
    def search(self, nums: List[int], target: int) -> int:

        """
        In this problem, it's the same approach as the of finding the minimum value in the core concept of binary search, but this time we have to check another condition which is, checking each half before switching `r:=m-1` or `l:=m+1`.
        """
        
        n = len(nums)
        l = 0
        r = n - 1

        while l <= r:
            m = l + (r - l) // 2

            if nums[m] == target:
                return m

            if nums[l] <= nums[m]:
                if nums[l] <= target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1

            else:
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1

        return -1