class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        Since the value of `h` is between 1 and the max of the piles, we can just calculate the interval and start the search that way we will have a much simpler problem which is a binary search.

        PS: this is the point where i decided to start commenting my code to understand later
        """
        l = 1
        r = max(piles)
                
        #initialize to the right because that's the worst case scenario and it can only get better
        res = r

        while l <= r:
            
            #calculates the value of the middle with superior rounding
            m = l + (r-l) // 2

            #calculates the total_hours it takes to eat all the piles of bananas
            m_out = total_hours = sum((pile + m - 1) // m for pile in piles)
            
            #we only to affect the value of m to res in this case not the other one
            if m_out <= h:
                r = m-1
                res = m
            
            if m_out > h:
                l = m+1
                
        return res
