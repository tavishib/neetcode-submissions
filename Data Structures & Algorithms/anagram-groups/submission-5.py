class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = {}
        for str in strs:
            unscrambled = "".join(sorted(str))
            if unscrambled in anagramMap:
                anagramMap[unscrambled].append(str)
            else:
                anagramMap[unscrambled] = [str]
        ans = []
        for anagram in anagramMap:
            ans.append(anagramMap[anagram])
        return ans