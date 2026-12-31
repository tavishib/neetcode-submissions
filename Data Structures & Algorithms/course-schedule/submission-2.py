class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        left = [0]*numCourses
        unlocks = {}

        for prereq in prerequisites:
            if prereq[1] in unlocks:
                unlocks[prereq[1]].append(prereq[0])
            else:
                unlocks[prereq[1]] = [prereq[0]]
            left[prereq[0]] += 1
        
        q = collections.deque()

        for i in range(numCourses):
            if left[i] == 0:
                q.append(i)
        
        numDone = 0

        while q:
            course = q.popleft()
            numDone += 1
            if course in unlocks:
                for c in unlocks[course]:
                    left[c] -= 1
                    if left[c] == 0:
                        q.append(c)
        
        return numDone == numCourses