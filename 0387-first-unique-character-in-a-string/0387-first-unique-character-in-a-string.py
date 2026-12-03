class Solution(object):
    def firstUniqChar(self, s):
        count={}

        for ch in s:
            if ch in count:
                count[ch]+=1
            else:
                count[ch]=1

        for ch in range (len(s)):
            if count[s[ch]]==1:
                return ch
        
        return -1
