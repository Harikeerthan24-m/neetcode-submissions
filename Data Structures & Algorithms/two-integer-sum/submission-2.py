class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash = {}
        for i in range(len(nums)):
            # target - i 
            other_val = target - nums[i] 
            if other_val not in hash:
                hash[nums[i]] = i 
            else:
                return [hash[other_val] , i] 
        return "No matching values found"
        