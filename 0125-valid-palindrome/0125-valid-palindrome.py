class Solution(object):
    def isPalindrome(self, s):
        n=len(s)
        left=0
        right=n-1

        while left < right:
            
            if not s[left].isalnum():
                left=left+1
            
            elif not s[right].isalnum():
                right=right-1

            else: 
                
                if s[left].lower()!=s[right].lower():
                    return False
                
                left=left+1
                right=right-1
        
        return True
