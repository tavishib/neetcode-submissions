class TimeMap:

    def __init__(self):
        self.mapSquared = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        mapSquared = self.mapSquared
        """if key in mapSquared:
            if timestamp in mapSquared[key]:
                mapSquared[key][timestamp].append(value)
            else:
                mapSquared[key][timestamp] = value"""
        if key not in mapSquared:
            mapSquared[key] = {}
        mapSquared[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        mapSquared = self.mapSquared
        if key not in mapSquared:
            return ""
        if timestamp in mapSquared[key]:
            val = mapSquared[key][timestamp]
        else:
            sortedKey = sorted(mapSquared[key])
            print(sortedKey)
            curr = 0
            val = ""
            while curr < len(sortedKey) and sortedKey[curr] < timestamp:
                val = mapSquared[key][sortedKey[curr]]
                curr += 1
        return val