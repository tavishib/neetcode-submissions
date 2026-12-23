class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anaMap = {}
        for string in strs:
            sortedString = "".join(sorted(string))
            if sortedString in anaMap:
                anaMap[sortedString].append(string)
            else:
                anaMap[sortedString] = [string]
        ans = []
        for item in anaMap:
            ans.append(anaMap[item])
        return ans