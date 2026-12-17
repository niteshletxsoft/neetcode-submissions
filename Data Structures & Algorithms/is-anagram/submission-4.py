class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        data = {}
        for i in s:
            if i not in data:
                data[i] = 1
            else:
                data[i] += 1
        for i in t:
            if i not in data:
                return False
            else:
                data[i] -= 1
        for i, a in data.items():
            if a > 0:
                return False
        return True