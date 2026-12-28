class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_hash = {n: i for i, n in enumerate(nums)}
        for i, n in enumerate(nums):
            comp = target - nums[i]
            if (j := nums_hash.get(comp, None)) != None and i != j:
                return [i, j]
        
        return []