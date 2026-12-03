class Solution(object):
    def isAnagram(self, s, t):
        freq={}

        for ch in s:
            if ch not in freq:
                freq[ch]=1
            else:
                freq[ch]+=1

        for ch in t:
            if ch not in freq:
                return False
            
            freq[ch]-=1
        
        for ch in freq:
            if freq[ch]!=0:
                return False
        
        return True
        
