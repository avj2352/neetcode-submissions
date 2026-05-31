class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        using hashmap / set (set)
        """
        # edge case
        if len(nums) <= 1:
            return False
        visited = set()
        for n in nums:
            if n in visited:
                return True
            visited.add(n)
        return False

         