from collections import defaultdict

class Solution:
    def buildKey(self, s: str) -> tuple[int, ...]:
        key = [0] * 26
        for c in s:
            key[ord(c) - ord("a")] += 1 # 'a' is index 0
        return tuple(key)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # group by key, where a key is a tuple consisting of all 26 characters mapped to their count
        anagrams = defaultdict(list)
        for s in strs:
            anagrams[self.buildKey(s)].append(s)
        return list(anagrams.values())
