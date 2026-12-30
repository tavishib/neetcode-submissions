class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        left = [0] * numCourses   # prereqs left for each course
        unlocks = {}              # course -> courses that need it

        # 1. for each [course, pre]: update left and unlocks
        for prereq in prerequisites:
            if prereq[1] in unlocks:
                unlocks[prereq[1]].append(prereq[0])
            else:
                unlocks[prereq[1]] = [prereq[0]]
            left[prereq[0]] += 1
        # 2. put every course with 0 left in the queue
        q = collections.deque()
        for i in range(numCourses):
            if left[i] == 0:
                q.append(i)
        # 3. while the queue isn't empty:
        #       take a course, add 1 to numDone
        #       for each course it unlocks: lower its count,
        #       and if it hits 0, add it to the queue
        numDone = 0
        while q:
            course = q.popleft()
            numDone += 1
            if course in unlocks:
                for c in unlocks[course]:
                    left[c] -= 1
                    if left[c] == 0:
                        q.append(c)
        # 4. did we take every course?
        return numDone == numCourses