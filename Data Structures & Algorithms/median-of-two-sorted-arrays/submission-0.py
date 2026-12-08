class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #Always B-search the smaller array so j never goes Out Of Bound
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n= len(nums1), len(nums2)
        total = m+n
        half = (total+1)//2

        l=0
        r=m

        while l <= r:
            i = l+(r-l) // 2
            j = half - i

            L1  = nums1[i - 1] if i > 0 else float("-inf")
            R1 = nums1[i]     if i < m else float("inf")
            L2  = nums2[j - 1] if j > 0 else float("-inf")
            R2 = nums2[j]     if j < n else float("inf")

            # Valid partition found
            if L1 <= R2 and L2 <= R1:
                if total % 2 == 1:
                    return float(max(L1, L2))
                return (max(L1, L2) + min(R1, R2)) / 2.0

            # Too many elements taken from nums1; move cut left
            elif L1 > R2:
                r = i - 1

            # Too few elements taken from nums1; move cut right
            else:
                l = i + 1

        return 0.0