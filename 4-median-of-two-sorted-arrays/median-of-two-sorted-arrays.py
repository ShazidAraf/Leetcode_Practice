class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """

        # A smaller and B larger array

        if len(nums1)>len(nums2):
            B = nums1
            A = nums2
        else:
            A = nums1
            B = nums2

        # mid point
        l = 0
        h = len(A)
        total =len(A)+len(B) 
        mid = total//2

        while l<=h:

            cutA = (l+h)//2
            cutB = mid - cutA

            # left = just before the cut, right = just after it
            leftA = A[cutA - 1] if cutA > 0 else float('-inf')
            rightA = A[cutA] if cutA < len(A) else float('inf')

            leftB = B[cutB - 1] if cutB > 0 else float('-inf')
            rightB = B[cutB] if cutB < len(B) else float('inf')


            if leftA>rightB:
                h = cutA-1
            elif leftB>rightA:
                l = cutA+1

            else:
                if total%2==1:
                    return min(rightA,rightB)
                else:
                    return (max(leftA, leftB) + min(rightA, rightB)) / 2.0






                

