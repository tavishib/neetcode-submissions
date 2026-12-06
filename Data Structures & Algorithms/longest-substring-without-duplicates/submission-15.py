class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) < 2:
            return len(s)
        l = 0
        r = 1
        cmap = {}
        cmap[s[l]] = 0
        longest = 0
        while r < len(s):
            if s[r] in cmap and cmap[s[r]] >= l:
                longest = max(longest, r-l)
                l = cmap[s[r]]+1
                cmap[s[r]] = r
            else:
                cmap[s[r]] = r
            r = r + 1
        return max(longest, r-l)