class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = {}
        for string in strs:
            sortedString = "".join(sorted(string))
            if sortedString in anagramMap:
                anagramMap[sortedString].append(string)
            else:
                anagramMap[sortedString] = [string]
        return list(anagramMap.values())