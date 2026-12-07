class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        maps = {')':'(', '}':'{', ']':'['}
        openOrder = []
        for c in s:
            if c in maps:
                if openOrder and maps[c] == openOrder[-1]:
                    openOrder.pop()
                else:
                    return False
            else:
                openOrder.append(c)
        if openOrder:
            return False
        return True