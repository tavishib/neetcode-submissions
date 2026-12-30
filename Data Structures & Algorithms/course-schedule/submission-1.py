class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        left = [0] * numCourses
        unlock = {}

        for prereq in prerequisites:
            if prereq[1] in unlock:
                unlock[prereq[1]].append(prereq[0])
            else:
                unlock[prereq[1]] = [prereq[0]]
            left[prereq[0]] += 1
        
        q = collections.deque()
        for i in range(numCourses):
            if left[i] == 0:
                q.append(i)
        
        numDone = 0
        while q:
            course = q.popleft()
            numDone += 1
            if course in unlock:
                for u in unlock[course]:
                    left[u] -= 1
                    if left[u] == 0:
                        q.append(u)
        return numDone == numCourses