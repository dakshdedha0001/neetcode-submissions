class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n={}
        for i in range (len(nums)):
            need= target-nums[i]
            if need in n:
                return [n[need],i]
            n[nums[i]] = i


        
        