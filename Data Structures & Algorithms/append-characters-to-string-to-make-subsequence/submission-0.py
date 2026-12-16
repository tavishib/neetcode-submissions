class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        pointer = 0
        for i in range(len(s)):
            if s[i] == t[pointer]:
                pointer += 1
            if pointer == len(t):
                return 0
        return len(t) - pointer