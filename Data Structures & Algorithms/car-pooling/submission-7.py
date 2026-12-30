class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        if len(trips) < 2:
            return True

        trips = sorted(trips, key = lambda x : x[1])
        starts = []
        ends = []
        for i in range(len(trips)):
            starts.append([trips[i][0], trips[i][1]])
            ends.append([trips[i][0], trips[i][2]])
        starts = sorted(starts, key = lambda x : x[1])
        ends = sorted(ends, key = lambda x : x[1])
        s = e = 0
        remSeats = capacity

        while s < len(starts):
            if starts[s][1] < ends[e][1]:
                remSeats -= starts[s][0]
                s += 1  
                if remSeats < 0:
                    return False
            else:
                remSeats += ends[e][0]
                e += 1
            
        return True
