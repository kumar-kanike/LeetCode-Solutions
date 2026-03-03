import numpy
class MedianFinder:
    def __init__(self):
        self.arr=[]

    def addNum(self, num: int) -> None:
        self.arr.append(num)
        self.arr.sort()
    
    def findMedian(self) -> float:
        n = len(self.arr)
        mid = n // 2

        if n % 2 == 1:
            return float(self.arr[mid])
        else:
            return (self.arr[mid - 1] + self.arr[mid]) / 2


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()