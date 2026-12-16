class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        fromLeft = [1 for _ in range(n)]
        fromRight = [1 for _ in range(n)]
        for i in range(1, n):
            if (nums[i]>=nums[i-1]):
                fromLeft[i] = fromLeft[i-1] + 1
            if (nums[n-i-1]<=nums[n-i]):
                fromRight[n-i-1] = fromRight[n-i] + 1
        ans = min(max(fromLeft)+1,n)
        # see if we can bridge both sides
        for i in range(n):
            leftIndexVal = fromLeft[i-1] if (i>0) else 0
            rightIndexVal = fromRight[i+1] if (i+1<n) else 0
            # cannot bridge
            if 0<i<n-1 and nums[i-1] > nums[i+1]:
                ans = max(max(leftIndexVal, rightIndexVal) + 1, ans)
            else:
                ans = max(ans, leftIndexVal + rightIndexVal + 1)
        return ans
