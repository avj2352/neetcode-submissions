from typing import Dict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # intialize a character map
        char_map: Dict[str, int] = {x : s.count(x) for x in s}
        # check for occurances in 't' string
        for item in t:
            if item in char_map.keys():
                char_map[item] -= 1
            else:
                char_map[item] = 1
        return all(item == 0 for item in char_map.values())

        
        