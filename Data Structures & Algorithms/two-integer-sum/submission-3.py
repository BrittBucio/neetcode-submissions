class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        par = {}

        # formula = nums[i] + nums[j] = target
        # nums[j] = target - nums[i]
        
        for i, n in enumerate(nums):
            diff = target - n 
            if diff in par:
                return [par[diff], i]
            par[n] = i


        