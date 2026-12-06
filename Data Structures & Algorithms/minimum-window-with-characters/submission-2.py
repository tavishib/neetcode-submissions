class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tmap = {}
        tLen = len(t)
        #populating the hashmap with characters from t
        for c in t:
            if c in tmap:
                tmap[c] = tmap[c] + 1
            else:
                tmap[c] = 1
        #init values for left pointer and counter
        l = counter = 0
        ans = s
        #boolean to check if ans was updated or not
        val = False
        #for loop to slide through the string s
        for r in range(len(s)):
            if s[r] in tmap:
                tmap[s[r]] = tmap[s[r]] - 1
                if tmap[s[r]] + 1 > 0:
                    counter = counter + 1
            while counter == tLen:
                if r-l < len(ans):
                    ans = s[l:r+1]
                    val = True
                if s[l] in tmap:
                    tmap[s[l]] = tmap[s[l]] + 1
                    if tmap[s[l]] > 0:
                        counter = counter - 1
                l = l + 1
        if val:
            return ans
        return ""