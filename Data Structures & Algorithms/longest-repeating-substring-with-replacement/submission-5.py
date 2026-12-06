class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        count = {}
        maximumLength = 0
        for r in range(len(s)):
            if s[r] in count:
                count[s[r]] = count[s[r]] + 1
            else:
                count[s[r]] = 1
            frequency = max(count.values())
            windowLength = r - l + 1
            while windowLength - frequency > k:
                count[s[l]] = count[s[l]] - 1
                l = l + 1
                frequency = max(count.values())
                windowLength = r - l + 1
            maximumLength = max(maximumLength, windowLength)
        return maximumLength