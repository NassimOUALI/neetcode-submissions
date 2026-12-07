class Solution:
    def findMin(self, nums: List[int]) -> int:

        """
        So the problem is simple, we just need to look at it from another perspective. First we see that the array is sorted but rotated, meaning that there could be a condition that could tell us how to move to find that minimum, after thinking i came to the realization that, if we found a value in the middle and it was bigger than both `l` and `r` (and we know that `r` > `l` so we only compare to `r`) that means that the minimum value is to the right of the middle... otherwise if the value is smaller then it's on the left and we iterate.
        """

        n = len(nums)
        l = 0
        r = n - 1

        while l < r:
            m = l + (r - l) // 2

            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m

        return nums[l]