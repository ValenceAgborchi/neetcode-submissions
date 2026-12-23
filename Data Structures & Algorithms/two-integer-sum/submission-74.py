class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ourmap = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in ourmap:
                return [ourmap[diff], i]
            ourmap[n] = i
            
        
        return []

