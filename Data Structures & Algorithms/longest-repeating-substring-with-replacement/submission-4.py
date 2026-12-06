class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = r = 0
        count = {}
        maximumLength = 0
        while r < len(s):
            if s[r] in count:
                count[s[r]] = count[s[r]] + 1
            else:
                count[s[r]] = 1
            mostFreqChar = (sorted(count, key = count.get, reverse = True))[0]
            frequency = count[mostFreqChar]
            windowLength = r - l + 1
            while windowLength - frequency > k:
                count[s[l]] = count[s[l]] - 1
                l = l + 1
                mostFreqChar = (sorted(count, key = count.get, reverse = True))[0]
                frequency = count[mostFreqChar]
                windowLength = r - l + 1
            maximumLength = max(maximumLength, windowLength)
            """if windowLength - frequency <= k:
                maximumLength = max(maximumLength, windowLength)
            else:
                count[s[l]] = count[s[l]] - 1
                l = l + 1"""
            r = r + 1
        return maximumLength