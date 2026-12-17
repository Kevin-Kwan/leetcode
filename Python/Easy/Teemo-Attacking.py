class Solution(object):
    def findPoisonedDuration(self, timeSeries, duration):
        """
        :type timeSeries: List[int]
        :type duration: int
        :rtype: int
        """
        totalTime = 0
        n = len(timeSeries)
        for i in range(n-1):
            diffTime = timeSeries[i+1]-timeSeries[i]
            if diffTime >= duration:
                totalTime+=duration
            else:
                totalTime+=diffTime
        return totalTime+duration


