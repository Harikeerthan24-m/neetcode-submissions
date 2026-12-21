class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        nums.sort() # [-4,-1,-1,0,1,2]
        n = len(nums)
        for i in range(n):
            l = i + 1
            r = n - 1
            while l < r:
                val = nums[i] + nums[l] + nums[r]
                if val == 0:
                    tmp = [nums[i],nums[l],nums[r]]
                    res.add(tuple(tmp))
                    l+=1
                    r-=1
                elif val < 0:
                    l+=1
                else:
                    r-=1

        return [list(i) for i in res]
