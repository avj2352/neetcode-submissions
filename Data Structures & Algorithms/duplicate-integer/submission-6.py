from typing import Set
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # using a dictionary
        visited: Set[int] = set()
        for item in nums:
            if item in visited:
                return True
            visited.add(item)
        # default - no duplicates found
        return False
        