class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # edge case
        if len(s) != len(t):
            return False
        # counting pattern algorithm
        visited = { x: s.count(x) for x in s};
        for y in t:
            if y in visited:
                visited[y] -= 1
        for value in visited.values():
            if value != 0:
                return False
        return True

        