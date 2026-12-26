class Solution:
    def isValid(self, s: str) -> bool:
        pattern = []
        rules = {
            "(": ")",
            "{": "}",
            "[": "]"
        }
        for c in s:
            if rules.get(c):
                pattern.append(c)
            elif len(pattern) > 0 and rules.get(pattern[-1]) == c:
                pattern.pop()
            else:
                return False
        if len(pattern) == 0:
            return True
        return False