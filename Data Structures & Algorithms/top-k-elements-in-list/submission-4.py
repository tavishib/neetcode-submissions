class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nmap = {}
        for n in nums:
            if n in nmap:
                nmap[n] = nmap[n] + 1
            else:
                nmap[n] = 1
        sortedlist = sorted(nmap, key = nmap.get, reverse = True)
        return sortedlist[:k]