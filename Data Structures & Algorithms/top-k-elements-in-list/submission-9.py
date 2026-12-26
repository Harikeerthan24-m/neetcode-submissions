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

        '''# sort it 
        ans.sort(reverse=True,key=lambda x : x[1])

        # extract it 
        ans_lst = [i[0] for i in ans[:k]]
        return ans_lst
        '''

        # optimal way - using the bucket sort 
        
        # 1. create a bucket 
        bucket = [[] for i in range(len(nums) + 1)]

        # 2. place the key in bucket based on the values 
        for key , val in freq.items():
            bucket[val].append(key)

        # 3. return as list in reverse order 
        ans = [] 
        for i in range(len(bucket) - 1 , -1 , -1):
            for j in bucket[i]:
                if len(ans) == k:
                    break 
                ans.append(j)

        return ans
