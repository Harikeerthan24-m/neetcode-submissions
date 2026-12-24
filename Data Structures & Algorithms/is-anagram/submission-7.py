class Solution:
    def isAnagram(self, s: str, t: str) -> bool: 
        # take freq of one val => freq of s in dict()
        # so freq of t is present means reduce that freq[t] count , if all count is 0 , then its true else false 
        if len(s) != len(t):
            return False
    
        freq = {}
        for i in s:
            freq[i] = freq.get(i , 0 ) + 1
        
        for j in t:
            if j in freq.keys():
                freq[j] -= 1

        for k , v in freq.items():
            if v != 0 :
                return False
        
        return True
        
