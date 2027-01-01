class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        ans = []
        left = [0]*numCourses
        unlocks = {}
        
        for pre in prerequisites:
            if pre[1] in unlocks:
                unlocks[pre[1]].append(pre[0])
            else:
                unlocks[pre[1]] = [pre[0]]
            left[pre[0]] += 1
        
        q = collections.deque()
        for i in range(numCourses):
            if left[i] == 0:
                q.append(i)
        
        numDone = 0
        while q:
            course = q.popleft()
            ans.append(course)
            numDone += 1
            if course in unlocks:
                for c in unlocks[course]:
                    left[c] -= 1
                    if left[c] == 0:
                        q.append(c)
        
        if numDone == numCourses:
            return ans
        return []