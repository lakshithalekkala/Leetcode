class Solution(object):
    def largestNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: str
        """


        """
        str_nums=[]
        for num in nums:
            str_nums.append(str(num))
        n=len(str_nums)
        for i in range(n):
            for j in range(i+1,n):
                if str_nums[i]+str_nums[j]<str_nums[j]+str_nums[i]:
                    str_nums[i],str_nums[j]=str_nums[j],str_nums[i]
        if str_nums[0]=="0":
            return "0"
        result=""
        for s in str_nums:
            result+=s
        return result
        """

        num=list(map(str,nums))
        num.sort(key=lambda x:x*10,reverse=True)
        ans="".join(num)
        if ans[0]=="0":
            return "0"
        else:
            return ans





       

        