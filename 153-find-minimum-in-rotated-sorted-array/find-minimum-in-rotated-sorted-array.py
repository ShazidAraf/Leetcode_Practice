class Solution(object):
    def findMin(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        l = 0
        h = len(nums)-1

        while l<=h:
            m = (l+h)//2

            if nums[m]>nums[h]:
                l = m+1
            elif nums[m]<nums[h]:
                h = m
            else:
                return nums[m]