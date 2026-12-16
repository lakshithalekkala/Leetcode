class Solution(object):
    def evalRPN(self, p):
        """
        :type tokens: List[str]
        :rtype: int
        """
        
        s=[]
        for i in p:
            if i in "+-*/":
                b=s.pop()
                a=s.pop()
                if i=="+":
                    s.append(a+b)
                elif i=="-":
                    s.append(a-b)
                elif i=="*":
                    s.append(a*b)
                elif i=="/":
                    s.append(int(a/b))
            else:
    
                s.append(int(i))

        return s[0]
        