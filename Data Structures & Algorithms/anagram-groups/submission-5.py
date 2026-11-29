from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashed = defaultdict(list)
        for s in strs:
            key = [0] * 26
            for letter in s:
                key[ord(letter) - ord("a")] += 1
            key = tuple(key)
            hashed[key].append(s)

        return list(hashed.values())
        