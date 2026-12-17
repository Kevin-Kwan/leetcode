class Solution(object):
    def peakValleyDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        answer = 0
        n = len(nums)
        for i in range(1, n-1):
            if nums[i + 1] < nums[i] > nums[i - 1]:
                answer+=nums[i]
            elif nums[i + 1] > nums[i] < nums[i - 1]:
                answer-=nums[i]
        return answer
