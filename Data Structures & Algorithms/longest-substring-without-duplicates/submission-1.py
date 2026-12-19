class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l , r = 0 , 0
        res = 0 
        sub_str = set()
        n = len(s)

        while r < n:
            while s[r] in sub_str:
                sub_str.remove(s[l])
                l+=1
            if s[r] not in sub_str:
                sub_str.add(s[r])
                res = max(res , r - l + 1)
                r+=1

        return res 
        