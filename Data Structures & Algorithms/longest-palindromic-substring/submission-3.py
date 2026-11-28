class Solution:
    def longestPalindrome(self, s: str) -> str:
        longy=""
        if(len(s)==1):
            return s
        for i in range(0,len(s)):
            for j in range(i,len(s)+1):
                subby=s[i:j]
                if(subby[::-1]==subby):
                    if(len(subby)>len(longy)):
                        longy=subby
        return longy