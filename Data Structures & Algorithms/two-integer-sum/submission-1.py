class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sorted_nums = sorted([(n, i) for i, n in enumerate(nums)])
        i = 0
        j = len(nums) - 1
        while i < j:
            _sum = sorted_nums[i][0] + sorted_nums[j][0]
            if _sum == target:
                return [
                    min(sorted_nums[i][1], sorted_nums[j][1]),
                    max(sorted_nums[i][1], sorted_nums[j][1])    
                ]
            
            if _sum < target:
                i += 1
            elif _sum > target:
                j -= 1 
        return [-1,-1]