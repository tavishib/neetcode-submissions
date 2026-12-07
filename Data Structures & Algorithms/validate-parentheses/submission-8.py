class Solution:
    def isValid(self, s: str) -> bool:
        opening = {'(':0, '{':1, '[':2}
        closing = {')':0, '}':1, ']':2}
        openOrder = []
        for c in s:
            if c in opening:
                openOrder.insert(0, opening[c])
            elif c in closing:
                if len(openOrder) == 0 or closing[c] != openOrder[0]:
                    return False
                openOrder.pop(0)
        if len(openOrder) == 0:
            return True
        return False