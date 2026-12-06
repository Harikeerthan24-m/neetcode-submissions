class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = {}

        if len(s) != len(t):
            return False

        for i in s: # O(n)
            freq[i] = freq.get(i,0) + 1

        print(freq)

        # compare with the t 
        for st in t: # O(n)
            print(st)
            if st not in freq or freq[st] == 0: # O(1)
                return False 
            else:
                freq[st] -= 1

        return True
  