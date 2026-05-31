from typing import Dict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memory: Dict[int, int] = {}

        # first pass
        for i, n in enumerate(nums):
            memory[n] = i
        # second pass
        for i, n in enumerate(nums):
            diff = target - n
            if diff in memory and memory[diff] != i:
                return [i, memory[diff]]
        return []
    