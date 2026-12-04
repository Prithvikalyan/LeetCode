class Solution(object):
    def longestCommonPrefix(self, strs):

        result=""
        first=strs[0]

        for i in range(len(first)):
            for j in range(1,len(strs)):

                if i >= len(strs[j]) or first[i] != strs[j][i]:

                    return result

            result=result+first[i]

        return result
