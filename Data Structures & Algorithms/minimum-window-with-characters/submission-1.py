class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tmap = {}
        tLen = len(t)
        for c in t:
            if c in tmap:
                tmap[c] = tmap[c] + 1
            else:
                tmap[c] = 1
        l = counter = 0
        ans = s
        val = False
        for r in range(len(s)):
            if s[r] in tmap and tmap[s[r]] > 0:
                tmap[s[r]] = tmap[s[r]] - 1
                counter = counter + 1
            elif s[r] in tmap:
                tmap[s[r]] = tmap[s[r]] - 1
            while counter == tLen:
                if r-l < len(ans):
                    ans = s[l:r+1]
                    val = True
                if s[l] in tmap:
                    tmap[s[l]] = tmap[s[l]] + 1
                if s[l] in tmap and tmap[s[l]] > 0:
                    counter = counter - 1
                l = l + 1
        if val:
            return ans
        return ""
            