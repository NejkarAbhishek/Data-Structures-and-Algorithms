class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        subsets, curSet = [], []
        self.helper (0,candidates, curSet, subsets,target)
        
        return subsets


    
    def helper(self, i, nums, curSet, subsets, target):
        if sum(curSet) > target or i >= len(nums):
            return
        
        if sum(curSet) == target:
            subsets.append(curSet.copy())
            return
        
        curSet.append(nums[i])
        self.helper(i, nums, curSet, subsets,target)
        curSet.pop()

        self.helper(i+1,nums, curSet, subsets,target)