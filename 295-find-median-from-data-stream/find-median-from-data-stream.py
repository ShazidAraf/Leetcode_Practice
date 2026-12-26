import heapq

class MedianFinder(object):

    def __init__(self):

        self.small = [] # Needs Max heap
        self.large = [] # Needs Min Heap
        

    def addNum(self, num):
        """
        :type num: int
        :rtype: None
        """
        heapq.heappush(self.large,num)
        top = heapq.heappop(self.large)
        heapq.heappush(self.small,-top)

        if len(self.small)> len(self.large):
            top = heapq.heappop(self.small)
            heapq.heappush(self.large,-top)

    def findMedian(self):
        """
        :rtype: float
        """

        if len(self.large)> len(self.small):
            return self.large[0]
        else:
            return (self.large[0] - self.small[0]) / 2.0
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()