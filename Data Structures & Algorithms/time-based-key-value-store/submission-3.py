class TimeMap:

    def __init__(self):
        self.keyMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keyMap:
            self.keyMap[key] = {}
        self.keyMap[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        keyMap = self.keyMap
        if key not in keyMap:
            return ""
        if timestamp in keyMap[key]:
            return keyMap[key][timestamp]
        else:
            sortedTimes = sorted(keyMap[key])
            curr = 0
            val = ""
            while curr < len(sortedTimes) and sortedTimes[curr] < timestamp:
                val = keyMap[key][sortedTimes[curr]]
                curr += 1
            return val