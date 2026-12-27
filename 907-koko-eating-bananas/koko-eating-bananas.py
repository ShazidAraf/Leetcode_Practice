import math

class Solution(object):

    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """

        low = 1
        high = max(piles)
        ans = high

        while low<=high:

            mid = (low+high)//2
            time = sum(math.ceil(float(i)/mid) for i in piles)
            # print(time)
            if time<=h:
                ans = mid
                high = mid-1
            else:
                low = mid+1

        return ans
            