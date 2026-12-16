class Solution(object):
    def isValid(self, text):
        """
        :type s: str
        :rtype: bool
        """
        s=[]
        paris={")":"(","}":"{","]":"["}
        for ch in text:
            if ch in paris.values():
                s.append(ch)
            elif ch in paris.keys():
                if not s or s[-1]!=paris[ch]:
                     return False
                s.pop()
        return not s

        