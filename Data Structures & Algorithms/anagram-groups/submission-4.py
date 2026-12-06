class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        amap = {}
        ans = []
        counter = 0
        for s in strs:
            sortedS = ''.join(sorted(s))
            if sortedS not in amap:
                amap[sortedS] = counter
                counter = counter + 1
                ans.append([])    
            ans[amap[sortedS]].append(s)
        return ans         
