class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        # return True for Alice win
        # return False for Bob win
        stones = 10
        while n>=stones:
            n-=stones
            stones-=1
        return stones%2==1
