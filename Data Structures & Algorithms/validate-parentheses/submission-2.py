class Solution:
    def isValid(self, s: str) -> bool:
        pattern = []
        rules = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        for c in s:
            if c in rules:
                top_element = pattern.pop() if pattern else '#'
                if rules[c] != top_element:
                    return False
            else:
                pattern.append(c)
                
        return not pattern