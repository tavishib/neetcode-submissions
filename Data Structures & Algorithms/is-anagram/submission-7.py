class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        smap = {}
        if len(s) != len(t):
            return False
        for c in s:
            if c in smap:
                smap[c] = smap[c] + 1
            else:
                smap[c] = 1
        for c in t:
            if c in smap and smap[c] != 0:
                smap[c] = smap[c] - 1
            else:
                return False
        return True