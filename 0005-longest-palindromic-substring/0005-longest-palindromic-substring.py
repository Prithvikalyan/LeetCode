class Solution(object):
    def longestPalindrome(self, s):
        result=""
        max_length=0

        for i in range(len(s)):

            left,right=i,i

            while left>=0 and len(s)>right and s[left]==s[right]:

                if right-left+1 > max_length:
                    max_length=right-left+1
                    result=s[left:right+1]

                left-=1
                right+=1

            
            left,right=i,i+1
            
            while left>=0 and len(s)>right and s[left]==s[right]:

                if right-left+1 > max_length:
                    max_length=right-left+1
                    result=s[left:right+1]

                left-=1
                right+=1
            
        return result