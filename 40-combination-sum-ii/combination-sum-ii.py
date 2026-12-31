class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        
        candidates.sort()
        subsets, curSet = [], []
        self.helper (0,candidates, curSet, subsets,target)
        return subsets


    
    def helper(self, i, nums, curSet, subsets, target):
        if sum(curSet) == target:
            subsets.append(curSet.copy())
            return
        
        
        
        
        if sum(curSet) > target or i >= len(nums):
            return
        
        
        
        curSet.append(nums[i])
        self.helper(i+1, nums, curSet, subsets,target)
        curSet.pop()


        while i + 1 < len(nums) and nums[i] == nums[i+1]:
            i=i+1
        self.helper(i+1,nums, curSet, subsets,target)