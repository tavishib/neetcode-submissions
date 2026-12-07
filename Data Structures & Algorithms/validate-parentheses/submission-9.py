class Solution:
    def isValid(self, s: str) -> bool:
        opening = {'(':0, '{':1, '[':2}
        closing = {')':0, '}':1, ']':2}
        openOrder = []
        for c in s:
            if c in opening:
                openOrder.append(opening[c])
            elif c in closing:
                if openOrder and closing[c] == openOrder[-1]:
                    openOrder.pop()
                else:
                    return False
        if openOrder:
            return False
        return True