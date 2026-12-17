class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        data = {}
        for i in range(0, len(s)):
            data[s[i]] =data.get(s[i], 0) + 1
            data[t[i]] =data.get(t[i], 0) - 1
        for i, a in data.items():
            if a > 0:
                return False
        return True