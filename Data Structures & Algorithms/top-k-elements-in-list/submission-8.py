import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # using the brute force 
        freq = {}

        # freq count 
        for i in nums:
            freq[i] = freq.get(i,0) + 1

        # convert it list
        ans = [(k,v) for k , v in freq.items()]

        # sort it 
        ans.sort(reverse = True , key = lambda x : x[1])

        # extract it 
        ans_lst = [i[0] for i in ans[:k]]
        return ans_lst
        
    