class Solution:
    def isAnagram(self, s: str, t: str) -> bool: 
        # take freq of one val => freq of s in dict()
        # so freq of t is present means reduce that freq[t] count , if all count is 0 , then its true else false 
        if len(s) != len(t):
            return False
    
        # freq = {}
        # for i in s: # O(n) - because incrementing as per the value in s
        #     freq[i] = freq.get(i , 0) + 1
        arr = [0] * 26

        for i in s:
            idx = ord('a') - ord(i)
            arr[idx] +=1

        for j in t: # O(n) - because incrementing as per the value in s
            idx = ord('a') - ord(j)
            if arr[idx] <= 0:
                return False
            arr[idx] -= 1

        return True
        
