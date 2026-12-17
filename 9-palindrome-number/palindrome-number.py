class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """

        """
        rev=0
        temp=x
        while temp>0:
            digits=temp%10
            rev=rev*10+digits
            temp//=10
        if rev==x:
            return True
        else:
            return False
        """
        x=str(x)
        if x==x[::-1]:
            return True
        return False

