class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        charMapS = {}
        charMapT = {}
        if len(s) != len (t):
            return False
        for i in range(len(s)):
            if s[i] in charMapS:
                if charMapS[s[i]] != t[i]:
                    return False
            else:
                charMapS[s[i]] = t[i]
            if t[i] in charMapT:
                if charMapT[t[i]] != s[i]:
                    return False
            else:
                charMapT[t[i]] = s[i]
        return True