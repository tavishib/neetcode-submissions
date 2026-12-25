class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) < 2:
            return len(s)

        left, right = 0, 1
        charMap = {}
        charMap[s[0]] = 0
        longestString = 0

        while left < right and right < len(s):
            if s[right] in charMap and charMap[s[right]] >= left:
                longestString = max(longestString, right-left)
                left = charMap[s[right]]+1
                charMap[s[right]] = right
            else:
                charMap[s[right]] = right
            right += 1
        
        return max(longestString, right-left)