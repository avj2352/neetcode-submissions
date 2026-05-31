class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # using 2 pointers
        # edge case
        if len(nums) <= 1:
            return False
        visited = set()
        for i in range(0,len(nums)):
            if nums[i] in visited:
                return True
            visited.add(nums[i])
        return False
         