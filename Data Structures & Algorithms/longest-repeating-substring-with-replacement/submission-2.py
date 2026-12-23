class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0 
        l , r = 0 , 0 
        maxf = 0 
        count = {}
        n = len(s)

        while r < n:
            # update count 
            count[s[r]] = count.get(s[r] , 0) + 1
            #update the maxf on that time
            maxf = max(maxf,count[s[r]])
            substr_wind = r - l + 1
            if (substr_wind - maxf) > k :
                count[s[l]] -= 1
                l+=1
            elif (substr_wind - maxf) <= k :
                res = max(res , substr_wind)
            r+=1

        return res